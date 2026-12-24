---
name: record-plugin-demo
description: Prepare and record a real plugin or MCP demonstration for a release or directory review, deliver the video privately for user review, revise or re-record it, and upload the exact approved video to GitHub release assets only after explicit user approval. Use for requests to demonstrate a plugin, record review evidence, or manage demo-video review and publication.
---

# Record Plugin Demo

Produce a demonstration of the real release, let the user review the actual video, and upload only the approved revision. Creating this skill or requesting a recording does not authorize uploading the video.

## 1. Establish the target

- Resolve the repository, release or source commit, plugin/package version, actual backend and intended host. Distinguish a source repository, an installed plugin and a deployed service; matching names do not prove they are synchronized.
- Read existing review cases, release notes and current submission requirements. For OpenAI submissions consult the official [submission guide](https://developers.openai.com/plugins/deploy/submission) and the available submission-preparation guidance. Do not assume case counts or requirements remain unchanged.
- Prefer an existing authorized development connection and sample data. Do not deploy, change audiences, create accounts or publish a release as a side effect of recording.
- Use [references/review-record.md](references/review-record.md) to track the target, cases, video revisions and approval.

## 2. Verify recording and execution capabilities

Discover separately the tools for controlling the intended host, calling the MCP, recording video, playing back the result, delivering a private review copy, and uploading release assets.

Computer control, screenshots and MCP calls do not by themselves provide video recording. A skill cannot grant a missing recorder or an authenticated ChatGPT session. If automatic recording is unavailable, guide the user to start and stop their screen recorder while the authorized real walkthrough is performed. If the intended host cannot be used, finish the script/fixtures and report the recording blocker; do not generate a substitute that appears to show a working integration.

For a ChatGPT plugin, record real interactions in ChatGPT with the relevant plugin connected. A terminal conversion, synthetic UI, edited tool response or slideshow is not evidence that the submitted ChatGPT integration works. Label any auxiliary CLI demonstration as such.

## 3. Rehearse and record

1. Draft natural prompts covering distinct supported workflows and relevant boundaries. State expected tools, inputs and observable results; use actual source behavior rather than invented features.
2. Run the cases with authorized sample data. Mark each Passed, Failed, Blocked or Not run and retain evidence. Fix or explain failures before recording; never relabel them to make a review pass.
3. Rehearse the host flow, connection state and sample files. Keep tokens, credentials, login codes, unrelated chats and personal documents out of the capture. Pause capture for sign-in and let the user perform required authentication.
4. Capture actual prompts, tool activity and results, with enough time to read them. Record silently by default. Do not fabricate results, reconstruct missing interactions or silently splice different release versions together.
5. Play back the saved video to check readable text, duration, coverage, playback, secret exposure and correspondence to the selected version. If playback cannot be verified, report that limitation.
6. Name each candidate revision distinctly and compute its SHA-256. Retain the source commit/package version and the case-run evidence.

## 4. Deliver for review and stop before upload

Save the candidate through the available private file-delivery workflow, following Library guidance where applicable. Provide the actual playable video or downloadable file, its revision, the demonstrated version and any known gaps.

Ask explicitly whether the user approves **that exact revision** for upload to **the specified repository and release**. Wait for their answer.

Until approved, do not put the video or frames, case attachments, or recordings in Git commits, LFS, GitHub Actions artifacts, release assets, public hosting, a pull request, or a submission-portal demo field. A private GitHub repository is still an upload to GitHub. Do not configure a workflow that uploads candidates before review.

Treat comments such as “looks promising,” requests for edits, or earlier permission to publish software releases as insufficient approval for the video. A clear approval already given for the exact unchanged candidate and destination is sufficient; do not ask twice.

On requested corrections, revise or re-record, verify playback again, compute the new hash, deliver the new revision and obtain approval for it. Any content or encoding change invalidates approval for the previous bytes. If approval is ambiguous, ask a short question identifying the candidate and destination.

## 5. Upload the approved video

- Reconfirm that the selected file hash matches the approved candidate and that the demonstrated version still matches the intended release.
- Prefer an MP4 release asset in the same repository rather than committing a large binary into source history. Use the user's chosen destination if different.
- Use supported authenticated GitHub tooling. Preserve the release's publication state; video approval alone does not authorize creating/publishing a software release or submitting an app for review.
- Preserve existing assets. Do not overwrite or delete an earlier video without authorization; use a distinct filename for a revision.
- Verify the upload receipt, filename, size, destination and checksum where available. On an uncertain result, inspect existing assets before retrying.
- Check whether intended reviewers can access the recording. A private-repository asset is not automatically accessible to external reviewers. Ask before changing repository visibility or placing the video at another host.
- Put the actual verified recording URL into the matching review materials only within the approved scope. Update ZIP-managed metadata when required; do not invent URLs or claim that upload means submission or approval.

## Automation boundary

Automate fixture preparation, authorized case execution, evidence collection, recording where supported, and checks. Keep candidate delivery and the approval pause in the workflow. A release trigger may prepare a candidate, but it must not upload candidate recordings to GitHub before approval. An unattended runner needs an authorized host session and recorder; do not put the user's ChatGPT password into automation.

Report the completed state precisely: Prepared, Recorded, Awaiting review, Changes requested, Approved for upload, Uploaded, or Blocked. If blocked, retain the work and identify the missing capability without claiming a video was created.
