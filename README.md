# The Debug Flow

An every-other-week note to customer engineers: what's new at Fortinet, what to patch, one product worth a closer look, and a trick for the gear they already own. It's a personal note from the account team, not an official Fortinet publication.

Live at **https://debugflow.fortijeff.com** (GitHub Pages, custom domain in `CNAME`).

## Layout

| Path | What it is |
|---|---|
| `/` (`index.html`) | Archive of every issue, newest first. Generated, don't hand-edit. |
| `/<number>/` | One issue per folder: `/0/`, `/1/`, `/2/`... These links are permanent. |
| `/latest/` | Redirects to the newest issue. Generated. |
| `issues.json` | The list of issues the archive is built from. |
| `extras.json` | The cards in the home page's Extras sidebar: standing pages that aren't issues. |
| `scripts/build.py` | Rebuilds `index.html` and `/latest/` from `issues.json` and `extras.json`. |
| `scripts/archive.template.html` | Look of the archive page. |
| `PUBLISHING.md` | How a new issue gets researched, drafted, reviewed and published. |

## Publish an issue

1. Add the issue as `<number>/index.html` (copy the previous issue and replace the content).
2. Add an entry to `issues.json`.
3. Run `python3 scripts/build.py`.
4. Open a PR. Merging to `main` publishes it.
