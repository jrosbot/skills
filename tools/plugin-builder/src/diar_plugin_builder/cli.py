#!/usr/bin/env python3
"""Build a portable plugin ZIP from a repository of shared skills."""

import argparse
import copy
import json
from pathlib import Path
import re
import struct
import sys
from urllib.parse import urlsplit
import zipfile



def contained(base, relative):
    raw = Path(relative)
    if raw.is_absolute() or '..' in raw.parts:
        raise ValueError(f'Unsafe relative path: {relative}')
    target = base / raw
    if any(p.is_symlink() for p in (target, *target.parents)):
        raise ValueError(f'Symlinks are not packaged: {relative}')
    if not target.resolve().is_relative_to(base.resolve()):
        raise ValueError(f'Path escapes source: {relative}')
    return target


def check_png(data):
    if len(data) < 33 or data[:8] != b'\x89PNG\r\n\x1a\n' or data[12:16] != b'IHDR':
        raise ValueError('The selected icon must be a PNG')
    width, height = struct.unpack('>II', data[16:24])
    if width != height or not 256 <= width <= 1024 or len(data) > 1024 * 1024:
        raise ValueError('Icon must be square, 256–1024 px and at most 1 MiB')


def build(name, destination, icon=None, draft=False, repo=None):
    repo = (repo or Path.cwd()).resolve()
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name):
        raise ValueError('Expected a lowercase plugin directory name')
    root = contained(repo, f'plugins/{name}')
    manifest = json.loads((root / 'plugin.json').read_text())
    config = json.loads((root / 'build.json').read_text())
    if manifest.get('name') != name:
        raise ValueError('Plugin directory and manifest name must match')
    version = manifest['version']
    if not re.fullmatch(r'(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?', version):
        raise ValueError('Expected a semantic version')
    if manifest.get('$schema') != 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json':
        raise ValueError('Unexpected portable manifest schema')
    extension = manifest['extensions']['com.openai']
    if manifest.get('apps') is not None or extension.get('apps') is not None or (root / '.app.json').exists():
        raise ValueError('Public uploads must not contain private app bindings')
    interface = extension['interface']
    for key, limit in [('displayName', 30), ('shortDescription', 30), ('developerName', 80), ('longDescription', 4000)]:
        value = interface.get(key)
        if not isinstance(value, str) or not value.strip() or len(value) > limit:
            raise ValueError(f'Invalid listing field: {key}')
    if interface.get('category') not in {'Business & Operations', 'Communication', 'Creativity', 'Data & Analytics', 'Developer Tools', 'Education & Research', 'Entertainment', 'Finance', 'Healthcare', 'Other', 'Productivity', 'Scientific Research', 'Security', 'Travel'}:
        raise ValueError('Unsupported listing category')
    files = {}
    mcp_file = contained(root, 'mcp.json')
    if mcp_file.is_file():
        mcp = json.loads(mcp_file.read_text())
        if mcp.get('$schema') != 'https://agent-plugins.org/schemas/1.0.0/mcp.schema.json':
            raise ValueError('Unexpected MCP schema')
        servers = mcp.get('mcpServers')
        if not isinstance(servers, dict) or not servers:
            raise ValueError('Expected at least one MCP server')
        for server in servers.values():
            url = urlsplit(server.get('url', ''))
            if server.get('type') != 'streamable-http' or url.scheme != 'https' or not url.hostname or url.username or url.password or url.fragment:
                raise ValueError('Expected a remote HTTPS MCP endpoint without embedded credentials')
            if server.get('headers') or server.get('env'):
                raise ValueError('Do not package MCP headers or environment credentials')
        files['mcp.json'] = mcp_file.read_bytes()
    for skill_name, source in config['skills'].items():
        skill_root = contained(repo, source)
        frontmatter = (skill_root / 'SKILL.md').read_text()
        if not frontmatter.startswith('---\n') or f'\nname: {skill_name}\n' not in frontmatter or '\ndescription: ' not in frontmatter:
            raise ValueError(f'Invalid skill frontmatter: {skill_name}')
        for file in sorted(skill_root.rglob('*')):
            if file.is_symlink():
                raise ValueError(f'Skill contains a symlink: {file}')
            if file.is_file():
                relative = file.relative_to(skill_root)
                if any(part.startswith('.') or part == '__pycache__' for part in relative.parts):
                    continue
                files[f'skills/{skill_name}/{relative.as_posix()}'] = file.read_bytes()
    if not files:
        raise ValueError('No skill files found')
    for key in ['logo', 'composerIcon', 'logoDark', 'composerIconDark']:
        reference = interface.get(key)
        if not reference:
            continue
        packaged_path = Path(reference).as_posix()
        contained(root, reference)  # Validate the archive path even for shared assets.
        if icon and key in {'logo', 'composerIcon'}:
            data = Path(icon).read_bytes()
        elif packaged_path in files:
            data = files[packaged_path]  # Reuse an asset already copied from its skill.
        else:
            file = contained(root, reference)
            if not file.is_file():
                if draft:
                    del interface[key]
                    continue
                raise ValueError(f'Missing icon: {reference}. Add it to the shared skill, supply --icon, or use --draft for an incomplete archive.')
            data = file.read_bytes()
        check_png(data)
        files[packaged_path] = data
    legacy = {key: copy.deepcopy(manifest[key]) for key in ['name', 'version', 'description', 'author', 'repository'] if key in manifest}
    legacy['skills'] = './skills'
    legacy['interface'] = copy.deepcopy(interface)
    legacy['extensions'] = {'com.openai': {key: copy.deepcopy(value) for key, value in extension.items() if key != 'interface'}}
    encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()
    files['plugin.json'] = encode(manifest)
    files['.codex-plugin/plugin.json'] = encode(legacy)
    destination.mkdir(parents=True, exist_ok=True)
    output = destination / f'{name}-{version}{"-draft" if draft else ""}.zip'
    if output.exists():
        raise ValueError(f'Refusing to overwrite: {output}')
    with zipfile.ZipFile(output, 'x', zipfile.ZIP_DEFLATED) as archive:
        for relative, data in sorted(files.items()):
            info = zipfile.ZipInfo(relative, date_time=(2020, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    with zipfile.ZipFile(output) as archive:
        if archive.testzip() is not None or set(archive.namelist()) != set(files):
            raise ValueError('Archive verification failed')
        for key in ['logo', 'composerIcon', 'logoDark', 'composerIconDark']:
            if interface.get(key) and Path(interface[key]).as_posix() not in archive.namelist():
                raise ValueError(f'Missing packaged asset: {key}')
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plugin')
    parser.add_argument('--repo', type=Path, default=Path.cwd(), help='Repository containing plugins/ and shared skills (default: current directory)')
    parser.add_argument('--output-dir', type=Path, help='ZIP output directory (default: <repo>/dist)')
    parser.add_argument('--icon', type=Path, help='Original PNG; use to supply an asset not yet committed')
    parser.add_argument('--draft', action='store_true', help='Omit missing icon references; output remains incomplete for submission')
    args = parser.parse_args()
    try:
        print(build(args.plugin, args.output_dir or args.repo / 'dist', args.icon, args.draft, args.repo))
        if args.draft:
            print('DRAFT: not submission-ready; check the plugin README.', file=sys.stderr)
    except (ValueError, KeyError, OSError) as exc:
        parser.exit(1, f'Build failed: {exc}\n')


if __name__ == '__main__':
    main()
