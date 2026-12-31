import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "skills/video-to-visual-guide/scripts/video_guide.py"
SPEC = importlib.util.spec_from_file_location("video_guide", SCRIPT)
guide = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(guide)


class HTMLInspection(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.images, self.links, self.scripts = set(), [], [], []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "img":
            self.images.append(attrs)
        if tag == "a":
            self.links.append(attrs["href"])
        if tag == "script":
            self.scripts.append(attrs)


class TestGuide(unittest.TestCase):
    def test_url(self):
        for url in ["https://youtu.be/0123456789A?t=5",
                    "https://www.youtube.com/watch?v=0123456789A&list=anything",
                    "https://youtube.com/shorts/0123456789A"]:
            self.assertEqual(guide.youtube_url(url), "https://www.youtube.com/watch?v=0123456789A")
        for url in ["https://fake.youtube.com/watch?v=0123456789A",
                    "https://www.youtube.com/playlist?list=foo",
                    "http://www.youtube.com/watch?v=0123456789A",
                    "https://user@youtube.com/watch?v=0123456789A"]:
            with self.assertRaises(ValueError):
                guide.youtube_url(url)

    def test_original_track_preference(self):
        meta = {"language": "ca", "subtitles": {"ca": [{}], "en": [{}]},
                "automatic_captions": {"ca-orig": [{}], "fr": [{}]}}
        self.assertEqual(guide.select_track(meta, None), ("ca", False))
        meta["subtitles"].pop("ca")
        self.assertEqual(guide.select_track(meta, None), ("ca-orig", True))
        self.assertEqual(guide.select_track(meta, "de"), (None, False))
        self.assertEqual(guide.select_track({"automatic_captions": {"es-orig": [{}], "en": [{}]}}, None), ("es-orig", True))

    def test_vtt_rolling_only_overlapping(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "auto.vtt"
            f.write_text("WEBVTT\n\n00:00:00.000 --> 00:00:03.000\nhello world\n\n"
                         "00:00:02.000 --> 00:00:05.000\nworld <c>again</c>\n\n"
                         "00:00:10.000 --> 00:00:12.000\nworld again\n", encoding="utf-8")
            self.assertEqual([x["text"] for x in guide.parse_captions(f, 15, rolling=True)],
                             ["hello world", "again", "world again"])
            self.assertEqual(guide.parse_captions(f, 15)[1]["text"], "world again")

    def test_moment_validation(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "m.json"
            f.write_text('[{"timestamp":62,"title":"Too late","summary":"x"}]')
            with self.assertRaises(ValueError):
                guide.moment_list(f, 60)

    def test_asr_provider_dispatch(self):
        fake_segments = [type("Segment", (), {"start": 0.1, "end": 1.0, "text": "hola"})()]
        class Model:
            def __init__(self, *a, **k):
                self.args, self.kwargs = a, k
            def transcribe(self, *a, **k):
                return iter(fake_segments), type("Info", (), {"language": "ca"})()
        with patch.dict(sys.modules, {"faster_whisper": type("Module", (), {"WhisperModel": Model})}):
            s, lang = guide.transcribe(Path("test.mp4"), "small", "cpu", "int8", "ca", 2)
        self.assertEqual(lang, "ca")
        self.assertEqual(s[0]["text"], "hola")

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
    def test_full_local_cli(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            video = d / "demo.mp4"
            # Original synthetic, silent video; no borrowed footage or music.
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                            "testsrc2=size=320x180:rate=2:duration=63",
                            "-c:v", "libx264", "-pix_fmt", "yuv420p", str(video)], check=True)
            captions = d / "demo.vtt"
            captions.write_text("WEBVTT\n\n00:00:01.000 --> 00:00:03.000\nSetup &amp; &lt;script&gt;\n\n"
                                "00:01:00.100 --> 00:01:02.000\nResult\n", encoding="utf-8")
            work, output = d / "work", d / "guide.html"
            subprocess.run([sys.executable, str(SCRIPT), "prepare", str(video), "--captions",
                            str(captions), "--work", str(work), "--title", "Test <guide>"], check=True)
            manifest = work / "manifest.json"
            assert json.loads(manifest.read_text())["transcript_source"] == "Supplied captions"
            moments = d / "moments.json"
            moments.write_text(json.dumps([{"timestamp": 61.0, "title": "Result <script>",
                                            "summary": "A generated demonstration."},
                                            {"timestamp": 62.95, "title": "Final moment",
                                             "summary": "Near the end of the video."}]))
            cmd = [sys.executable, str(SCRIPT), "render", str(manifest), "--output",
                   str(output), "--moments", str(moments)]
            subprocess.run(cmd, check=True)
            source = output.read_text()
            parser = HTMLInspection()
            parser.feed(source)
            self.assertEqual(parser.ids, {"minute-0", "minute-1"})
            self.assertEqual(len(parser.images), 4)
            self.assertIn("frame captured at 62.50s", source)
            self.assertTrue(all(i["src"].startswith("data:image/jpeg;base64,") and i["alt"] for i in parser.images))
            self.assertEqual(set(parser.links), {"#minute-0", "#minute-1"})
            self.assertFalse(parser.scripts)
            self.assertIn("Setup &amp; &lt;script&gt;", source)
            self.assertIn("Result &lt;script&gt;", source)
            self.assertIn("01:00", source)
            previous = output.read_bytes()
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertEqual(output.read_bytes(), previous)
            self.assertNotEqual(subprocess.run([sys.executable, str(SCRIPT), "prepare",
                "https://youtu.be/0123456789A", "--work", str(d/"denied")],
                capture_output=True).returncode, 0)


    @unittest.skipUnless(shutil.which("ffmpeg"), "FFmpeg required for JPEG fixture")
    def test_browser_export_cli(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            transcript = root / "transcript.txt"
            transcript.write_text("YouTube transcript\nVideo ID: 0123456789A\nLanguage: en\nCaptions: auto-generated\n\n"
                                  "[0:00] First line.\n[0:00] Second line.\n[0:15] Next block.\n[1:01] Final minute.\n")
            image = root / "preview.jpg"
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=c=red:s=64x64", "-frames:v", "1", str(image)], check=True)
            previews = root / "previews.json"
            previews.write_text(json.dumps([{"timestamp": 0, "file": "preview.jpg"}]))
            work = root / "work"
            cmd = [sys.executable, str(SCRIPT), "prepare-browser", "https://youtu.be/0123456789A",
                   "--transcript", str(transcript), "--duration", "63", "--title", "Test browser export",
                   "--previews", str(previews), "--work", str(work)]
            subprocess.run(cmd, check=True)
            manifest = work / "manifest.json"
            m = json.loads(manifest.read_text())
            self.assertIsNone(m["video"])
            self.assertEqual(len(m["segments"]), 3)
            self.assertEqual(m["segments"][0]["text"], "First line. Second line.")
            moments = root / "moments.json"
            moments.write_text('[{"timestamp":0,"title":"First chapter","summary":"Test"}]')
            output = root / "guide.html"
            subprocess.run([sys.executable, str(SCRIPT), "render", str(manifest), "--moments", str(moments), "--output", str(output)], check=True)
            text = output.read_text()
            parser = HTMLInspection(); parser.feed(text)
            self.assertEqual(parser.ids, {"minute-0", "minute-1"})
            self.assertEqual(len(parser.images), 1)
            self.assertIn("nearby frame, not exact capture", text)
            self.assertIn("No video or audio was downloaded", text)
            self.assertIn("First line. Second line.", text)
            self.assertIn("https://www.youtube.com/watch?v=0123456789A&amp;t=61s", text)
            cmd[3] = "https://youtu.be/ABCDEFGHIJK"
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)


if __name__ == "__main__":
    unittest.main()
