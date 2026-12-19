# collection

A static website that lists a personal CD collection, organized broadly by genre.

The site is plain HTML and CSS. There is no build step in this repository. GitHub Pages publishes the `gh-pages` branch (for the `paulomouat/collection` repository, that is `https://paulomouat.github.io/collection/`).

## Repository layout

| Path | Purpose |
| --- | --- |
| `index.html` | The landing page. It links to each genre list and to the contemporary composer index. |
| `medieval-renaissance-baroque-classical-romantic.html` | Hub page for early and classical music. It links to the four pages below. |
| `medieval-renaissance.html` | Medieval and Renaissance recordings. |
| `baroque-classical-romantic.html` | Baroque, Classical and Romantic recordings. |
| `jordi-savall.html` | Recordings with Jordi Savall. |
| `alpha-label.html` | Recordings from the Alpha label. |
| `experimental-microsound.html` | Experimental and microsound CDs. |
| `industrial-heavy-darkwave-ambient.html` | Industrial, heavy, darkwave and ambient CDs. |
| `electronic-instrumental.html` | Electronic and instrumental CDs. |
| `techno-dance.html` | Techno and dance CDs. |
| `jazz-world-acoustic.html` | Jazz, world and acoustic CDs. |
| `pop-mainstream.html` | Pop and mainstream CDs. |
| `soundtracks.html` | Soundtrack CDs. |
| `site.css` | The stylesheet for the pages in the repository root. |
| `fonts/` | Self-hosted Gelasio font files used by `site.css`. |
| `contempworks/` | Contemporary (20th/21st-century) classical works, by composer. See below. |
| `check-links.py` | Checks local links, anchors, duplicate ids and orphaned composer pages. |
| `update.sh` | Imports the latest `contempworks` pages and publishes the site. See below. |

### Genre pages

The genre pages in the repository root are edited by hand. Each page is a simple list of recordings and uses `site.css`.

### `contempworks/`

This directory holds the contemporary classical catalogue:

- `composerlist.html` – the alphabetical index of composers, with A–Z anchors.
- One page per composer, for example `nonoluigi.html` or `allende-blinjuan.html`. The file name is the surname followed directly by the given names (no separator), in lower case, without accents. Spaces inside a multi-word surname or given name become hyphens.
- `base.css`, `list.css` and `composer.css` – the shared stylesheet, and the stylesheets for the index and for the composer pages.

**Do not edit these pages by hand.** They are generated from XML data by the separate `contempworks` project. That project is expected to be checked out next to this one, at `../contempworks`. Its `generate.py` script writes the HTML into `../contempworks/generated/`. Refer to that project's README for the data format and the generator.

## Scripts

### `update.sh`

Copies the latest generated `contempworks` pages into this repository, commits them, and publishes the site.

Run it from the repository root:

```sh
./update.sh
```

The script does these steps in sequence:

1. Checks out `master` and pulls from `origin`.
2. Copies `../contempworks/generated/*.html` into `contempworks/`. The stylesheets are not copied; update them manually if they change.
3. Stages **all** changes in the working tree (`git add -A`) and commits them. The commit message is the first argument (`./update.sh "Added latest Nono."`), or "Updated contempworks." by default. If nothing changed, it skips the commit.
4. Pushes `master`.
5. Checks out `gh-pages`, pulls, merges `master` into it with the message "Merged latest from master", and pushes. This publishes the site.
6. Checks out `master` again.

Before you run it:

- Make sure that `../contempworks/generated/` is up to date (run `generate.py` in the `contempworks` project first).
- Commit or discard unrelated changes. Because the script uses `git add -A`, it commits everything in the working tree, including untracked files.
- The script stops at the first step that fails (`set -eu`). If a pull or merge fails, examine the repository state before you continue.
- Files that the generator no longer produces are not removed. Delete them yourself, then run `python3 check-links.py` to find orphaned pages.

### Typical workflow

1. Edit the XML data in `../contempworks`.
2. Run `python3 generate.py` in `../contempworks`.
3. Run `./update.sh` in this repository.

For changes to the genre pages only, edit the HTML, commit to `master`, and then merge `master` into `gh-pages` (or run `./update.sh`, which does the same and also copies the generated pages).

Run `python3 check-links.py` before you publish to catch broken links.

To preview the site locally, open `index.html` in a browser. All links are relative.
