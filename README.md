# Friday 5 PM Hotfix — the sharpest one-line commit message

[![make.fun](https://make.fun/badge/mend-friday-hotfix-9-des-2026.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Friday 5 PM Hotfix](https://img.shields.io/badge/make.fun-Friday%205%20PM%20Hotfix-blue)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

Entry for the [Friday 5 PM Hotfix](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1) bounty on make.fun ($2, 8 paid places).

## The line

> Hotfix: 5pm Friday deploy wiped 312 orders; restored from the 4:58 backup

73 characters. A real git commit subject: it names what broke (312 orders wiped by the 5pm Friday deploy) and that it is fixed (restored from the 4:58 backup — one minute before the deploy, so the hour itself supplies the wit). No filler, no ticket noise, no exclamation marks.

## How it works

`main.py` (Python standard library only) writes exactly that one line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). The competition gate requires `/output/entry.txt` to be UTF-8 text of 1–100 characters; this entry is 73 characters.

## Run

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
