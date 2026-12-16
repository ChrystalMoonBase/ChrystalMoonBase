# Sources and usage rules

This file explains how Chrystal Moon Base handles third-party information. The list itself is in [`SOURCES_REGISTER.csv`](./SOURCES_REGISTER.csv): one row per web source cited anywhere in this repository (280 rows on 15 Dec 2026).

This is a working note, not legal advice. Points marked **[?]** need review by someone with legal knowledge before they are relied on.

## Principles

1. We use free information, from whoever publishes it, and we search carefully.
2. Every source is credited, with the publisher named as the giver of the information.
3. Material numbers and engineering claims carry a cited source. Our own estimates and wishes are labelled as such ([V] source linked, [E] own estimate, [W] wish or decision, [?] unknown).
4. The design, the choices and the own estimates are the project's own work and stay recognisable as such.

## What we may take, in plain words

- **Facts and numbers** (a density, a diameter, a measured value): usable with credit. Facts are not the same as the way a paper or page expresses them **[?]**.
- **Text, figures, photographs, logos and code** of others: only if the licence allows it, and only after the licence has been checked for that item.
- **Credit is not permission.** Some licences require credit; credit alone never replaces a missing permission.

## Licence families

| Family | Typical use | Closed game (see below) |
|---|---|---|
| Public domain, CC0 | no conditions | allowed |
| CC BY and similar permissive | credit the author | allowed with credit |
| CC BY-SA, share-alike | derivatives must carry the same licence | not allowed in closed parts |
| CC BY-NC, non-commercial | non-commercial only | not allowed once the game earns money |
| "Free to read", no licence | reading only | not allowed |

## NASA material

The NASA media guidelines (https://www.nasa.gov/nasa-brand-center/images-and-media/, read 15 Dec 2026) say NASA content is generally not subject to copyright in the U.S., that NASA should be acknowledged as the source, and that these do not extend to:

- the NASA insignia, logotype and identifiers (never used by this project);
- third-party material shown on NASA sites with another holder's name (check each item);
- identifiable people (no astronauts or staff in our material);
- any suggestion that NASA endorses a product, service or activity.

Wording to use: "Based on data from NASA". Never "with NASA" or "approved by NASA".

## Licences of this project (current, from `LICENSE.md`)

- Hardware designs, schematics and documents: published under CC BY-NC 4.0 (attribution required, non-commercial); commercial use by written licence.
- Software: proprietary.

## The game (founder decision, 15 Dec 2026)

The 1:1 game of the base is software. As with the robot, the schematics are published (CC BY-NC 4.0) and anyone may build from them for non-commercial purposes, but the game's source code and project files are proprietary and are not published. Players may play it, review it and comment on it.

Consequences:

- Only sources that allow closed use go into the game: public domain, CC0, and permissive licences with credit. No share-alike or non-commercial material in the game.
- The register column `usable_in_closed_game` records this per source: `yes`, `no`, or `check` (not yet verified).
- The open repository keeps stating its own licences. Designs contributed by others come under CC BY-NC 4.0 plus the commercial licensing grant in `CONTRIBUTING.md`; whether that grant is enough for use inside a closed game needs legal review **[?]**.
- The game engine (probably Unreal) has its own terms, to be read before the engine is fixed **[?]**.
- Proposed sentence for `LICENSE.md`, after legal review: "The 1:1 simulation of the base and its source code are software and fall under the proprietary software licence; the designs and documents they are built from remain published under CC BY-NC 4.0." **[?]**

## How the register is kept

Column `usable_in_closed_game` (what may go into the closed game):

- `yes`: the source's own record says public use is permitted (verified) and credit is given. Figures with a third-party credit still need their own check.
- `numbers_only`: numbers and facts with credit only. No copied text, figures or logos. This is the default for papers, patents and company sites, and also the verified result where a record warns about third-party material or only allows government use.
- `check`: not usable until a person has read the source's terms and changed the status.
- `no`: not usable.
- `n/a`: not a source (for example a search page).

Column `licence_verified` says whether the licence was actually read. On 15 Dec 2026 the 37 NASA NTRS records were read one by one (33 read, 4 gave a server error and stay `check`), and a few arXiv abstract pages. Everything else uses the default rule and is **not** verified. Wikipedia is entered as `no` from general knowledge of its licence, not verified here.

Rules:

- Each used item gets the credit line: `Source: <publisher>, <title>, <URL>, accessed <date>.`
- New sources: add a row first, then use the information.
- Wikipedia is never a source for numbers; it is only used to find the primary source.
- An NTRS record statement covers the document, not necessarily every figure inside it.
