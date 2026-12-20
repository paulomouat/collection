# TODO: review of guessed tagging

Open items for the `cd-*` tags on the root pages. Nothing here is verified against the CDs. Tick an item off once it is checked and, if needed, corrected in the HTML.

## Current tag scheme

Each entry is a list item with these tags, separated by one space (no commas). `site.css` adds `margin-inline-start: 0.5em` to every tag except the first, and mutes `cd-label`, `cd-cat` and `cd-year`.

`<cd-artist>` `<cd-name>` `<cd-performer>` `<cd-label>` `<cd-cat>` `<cd-year>`

- `cd-artist`: every name before the title (composer, band, solo artist, several artists). This is settled; the old band, composer, ensemble and solo-artist guesses no longer matter.
- `cd-performer`: one tag per entry around all credited performers after the title.
- `cd-composer`: used only in one entry (see below).
- Placeholders `-` and `?` are tagged `cd-label`, `cd-cat` or `cd-year` by position.

## 1. Where the title ends and the performers begin

- [ ] **Titles that contain commas.** The title (`cd-name`) is the second field, or the first in the "Various composers" sections. It continues over following fields only if they start with a digit or a lowercase letter, or while a parenthesis is open. A title such as `Minnesänger, Troubadours, Trouvères` may still be cut short, and its leftover words tagged as performers. About 40 entries. I fixed 24 by hand in `alpha-label.html`, `jordi-savall.html` and `medieval-renaissance.html`, and there may be more.
- [ ] **Title-first entries outside the "Various composers" sections.** These can have a performer tagged as the title. I fixed `Mirangula - Georgian folk songs` and `Misa Criolla - Misa Flamenca` on `jazz-world-acoustic.html`. There may be others.
- [ ] **Composer first in the "Various composers" sections.** I fixed `Anthonius Divitis/Antoine de Févin` and `Guillaume IX d'Aquitaine`. Other entries may have a composer where I tagged the title.
- [ ] **`cd-composer`.** `Music By Bach's Students` lists its composers after the title (`Kirnberger/Goldberg/Abel/Krebs/Müthel`), so they are `cd-composer`. It is the only use of that tag. Decide whether to keep the tag or use `cd-performer` or plain text.
- [ ] **Performer tag boundaries.** The `/`, `,`, `&`, `+`, ` - ` and `with` between performers are inside the tag. So are leftovers such as `/etc` and a trailing ` ?`. Notes such as `(pack 2CD)` or `(Romanesca)` stay outside. Check the boundaries when the tag is styled.

## 2. Labels and catalogue numbers

- [ ] **Label or catalogue prefix?** Where a label name repeats in front of its own number, the name is also part of the catalogue number: `Kvitnu` / `Kvitnu 58`, `Line` / `Line 064`, `Mego`, `Dorobo`, `Neos`, `Minus`, `Ash International` / `Ash 1.7`, `Hat Hut` / `ezz-thetics 1016`. Other labels were split by a rule (the first all-caps or numeric word starts the catalogue number), for example `Alia Vox AV 9812`, `Astree Naive ES 9931`, `Opus 111 OPS 30-102`. Check any entry where the label looks wrong.
- [ ] **Labels mis-tagged as performers.** `Touch`, `Mute`, `Staalplaat`, `Shitkatapult` and `Retortae` were fixed by hand. Look for others.
- [ ] **No label in the text.** `The play of Daniel, The Dufay Collective, HMU 907479` has a catalogue number but no label, so there is no `cd-label`.
- [ ] **Placeholders.** Check that no `-` or `?` sits in the wrong slot (the tail is always label, number, year).
- [ ] **Two-year entries.** `1984, 1999` is one `cd-year` tag, assuming recording and release years. Check for entries where the first number is really a catalogue number.

## 3. Data problems found along the way

- [ ] `Kraftwerk, Tour de France Soundtracks, Astralwerks, ASW 91708-2 2003` had no comma before the year in the original text.
- [ ] `Harmonia Mundi HMX 2907160.64,  1995, 1997` had a double space and the year split across two fields.
- [ ] Entries left untagged by design: the hub page `medieval-renaissance-baroque-classical-romantic.html`, the `TBD` placeholders on `pop-mainstream.html` and `soundtracks.html`, and the nested track lists inside box-set entries.

## 4. Styling

- [ ] **Readability without commas.** Entries read `Artist Title Performer Label Number Year`, with only spacing and the muted colour to tell the fields apart. Check that they are still easy to scan. Styling `cd-name` (italic) and `cd-artist` (bold or a different colour) would help. Only `cd-label`, `cd-cat` and `cd-year` have colours so far.
- [ ] **Titles and performers run together.** A title such as `Concertos for Flute` is now followed directly by a performer. Check for entries where the boundary is hard to see. This also shows up wrong title boundaries (see section 1).
- [ ] **Gap size.** The margin adds to the normal space between tags, so the gap may look too wide. Lower it to about 0.25em if so.
- [ ] **Placeholders may look odd.** Entries with missing data read like `Erdenklang - -` or `Coil Graal CD 003 ?`. Hide or lighten the placeholder tags in CSS if that looks wrong.
- [ ] **Wrapping.** Long entries can break between tags. Check that the hanging indent still looks right when they wrap.
- [ ] **Copy and paste.** Copying an entry gives the fields separated by spaces, without commas.
- [ ] **Custom tags.** All `cd-*` tags are custom elements with no built-in meaning. A hyphen in the name keeps them valid HTML.

## 5. Maintenance

- [ ] **Hand-typing new entries.** New CDs need all the tags typed by hand to match the others. Consider generating the lists from a data file, as the `contempworks` project does, so nobody has to type them.
