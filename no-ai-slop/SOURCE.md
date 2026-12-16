# Source

- Upstream: https://github.com/petergyang/no-ai-slop/tree/main/skills/no-ai-slop
- Commit: 000650b156983f5159695b441477f4e63b25dc85 (2026-09-01, last change to this folder)
- Fetched: 2026-12-16 with `git clone`; this folder is an unchanged copy of the upstream folder
- Licence: MIT, see `LICENSE` (Peter Yang)
- Security check, 2026-12-16: static scan for install commands, URLs, hidden characters, base64 runs and instruction wording; ClamAV 1.5.5 (3,628,208 signatures), no findings. The repo's plugin manifest, CI workflow and build script were read; nothing from them is copied here.
- Used by the report skill as editing rules only. Its `eval.md` is part of this copy, but the report skill does not run that check. See `../report/SKILL.md`.
