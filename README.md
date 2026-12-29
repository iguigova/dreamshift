# QA: mail pictures with an empty height or width

The thread view of the Inbox shows a picture whose `height` or `width` is left empty (`<img width="600" height="">`), and still removes tracking pixels and hidden images.

- **Fix:** branch [`mail-image-empty-size`](https://github.com/iguigova/dreamshift/tree/mail-image-empty-size), commit `e3c198fa`, for [issue #8916](https://github.com/dreamshiftdev/dreamshift/issues/8916)
- **Compared with:** `master` at `6d4578aa`
- **Run on:** 2026-12-29, Linux, Node 22.21.1, Chrome 159

## Setup

Two instances of the real app ran side by side, one built from each commit, each with its own empty data folder. A stand-in answered for the Gmail API, so no real mailbox was read. Everything from the server's mail route to the page was the app's own code, and the pictures loaded through its image proxy. The scripts are in [`rig/`](rig).

Each instance held two mails:

1. One with a picture for each size below.
2. A [published newsletter](https://zazivljenje.com/newsletters/2023/11.html) with 12 pictures, 11 of them with an empty height.

## Results

| Test | Picture | Expected | `master` | Branch | Result |
| --- | --- | --- | --- | --- | --- |
| A1 | `width="600" height=""` | shows | removed | shows | pass |
| A2 | `width="" height="60"` | shows | removed | shows | pass |
| A3 | `width="" height=""` | shows | removed | shows | pass |
| A4 | `width="300" height=" "` | shows | removed | shows | pass |
| B1 | `width="600" height="100"` | shows | shows | shows | pass |
| B2 | no size | shows | shows | shows | pass |
| B3 | `width="100%" height="auto"` | shows | shows | shows | pass |
| C1 | `width="1" height="1"` | removed | removed | removed | pass |
| C2 | `width="600" height="0"` | removed | removed | removed | pass |
| C3 | `style="width:1px;height:1px"` | removed | removed | removed | pass |
| C4 | `height="" style="display:none"` | removed | removed | removed | pass |
| D1 | the newsletter's 12 pictures | 12 show | 1 shows | 12 show | pass |

| `master` | Branch |
| --- | --- |
| ![master: no picture under A1 to A4](master.png) | ![branch: a picture under A1 to A4](branch.png) |

## Checks

- The new test in `web/mailview.test.ts` fails with the rule from `master` and passes with the fix. It also fails with each of five broken versions of the rule.
- `pnpm typecheck`, `pnpm design:check`, `pnpm licenses:check`, the parity check and the private data scan pass.
- The full test suite ran in two shards: 9,041 tests, 9,027 passed, 0 failed, 14 skipped by the suite itself.
- The server-mode tests ran in four shards: 3,695 tests, 3,682 passed, 0 failed, 13 skipped. `scripts/smoke-server.sh` passes.

## Not covered

- **A mail received through a real Gmail account.** The stand-in returns the mail in Gmail's format.
- **The desktop app.** It loads the same page.
- **The phone apps.** Their Inbox shows a mail's text without its pictures, so the rule does not run there.
- **A tracking pixel that leaves both sizes empty.** It loads through the image proxy, as one with no size does on `master`.
