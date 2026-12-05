# Dragon Ball Universe — Story Studio Setup Pack

**Bot name**

`Dragon Ball Universe — Story`

**Public tagline** (enter manually; maximum 200 characters)

`An open-world Dragon Ball story. Train, explore, compete, travel the cosmos and shape the future of your chosen continuity.`

**Rating:** Safe

**Visibility:** Private

**Allow remixing:** OFF

**Show full definition publicly:** OFF

**Show Lorebook entries publicly:** OFF

## Bot-level tags

Activate the following selectable tags manually, in this order. Story bots leave the final two RPG/Game reserved slots unused.

`action`
`adventure`
`comedy`
`drama`
`fantasy`
`martial-arts`
`anime`
`manga`
`tournament`
`scenario`

## Look controls

**Frame:** Plain

**Name font** (`style_title`): Serif

**Name colour** (`style_title_color`): `#FFF4E8`

**Accent** (`style_accent`): `#E39B2E`

**Accent 2** (`style_accent2`): `#387EC0`

**Franchise chat stylesheet:** deferred. One shared Dragon Ball CSS theme will be created for Story and RPG after the remaining franchise bots are complete; chat themes remain last.

**Creator's Notes typography:** Georgia, serif. Preserve the full styled HTML already in the imported card's `creator_notes` field. Do not flatten or replace the dossier styling.

## Lorebook and summary

**Source Lorebook:** `Bots/Dragon Ball/Deployment Lorebooks/DB.Universal Lorebook.json` — 202 entries.

**Manual Lorebook summary** (maximum 600 characters)

`Manga-first Dragon Ball factual reference with 202 entries. The original manga is foundational; Super manga is the default post-manga continuation only when no other source is selected. Covers cosmology, Dragon Balls, ki, species, characters, factions, locations, techniques, transformations and major arcs. Super anime, DAIMA, GT, films, games and promotional branches remain distinct. This book is factual context, not RPG mechanics.`

The Character Card V2 includes a 202-entry embedded portability snapshot. Use either the embedded copy or the standalone source Lorebook as the active Story attachment, not both at once.

## Character Sheet and Story Tracker

**Character Sheet (`tracker_sheet`):** OFF

**Bonds (`tracker_bonds`):** ON

**Scene / World (`tracker_world`):** ON

**People / Cast (`tracker_cast`):** ON

**Choices (`tracker_choices`):** ON

**Extra Sheet Entries:** leave completely empty.

**Custom Blocks:** leave completely empty.

**Starting Values:** leave completely empty.

Use the same shared Story Tracker fields as the existing catalogue bots. Do not add Dragon Ball-specific tracker entries.

## Runtime model recommendations

**Recommended Model 1:** GLM 5.3 (Zhipu) — `fta/zai/glm-5.3`

**Recommended Model 2:** Kimi K3 (Moonshot) — `fta/kimi/k3`

Choose the best available high-context instruction-following model in Studio. These are catalogue recommendations, not a claim that the account's live model list or availability has been checked.

## Theme song

**Theme song (`char_song`):** leave blank for Model 1. No Dragon Ball track has been approved for the shared catalogue setup; do not assume a soundtrack is included in the card.

## Reader-supplied API-key permission

**Allow readers to use their own API key:** ON. This is a Studio/account or reader-side permission, not a Character Card V2 field. Do not store API keys or secrets in the card or repository.

## Character Card V2 / Studio separation

Keep Studio-only fields out of the import JSON:

- `data.tags`
- `data.character_book.description`
- the entire `data.extensions.goonpai` object

The tagline, tags, Lorebook summary, Look controls, trackers, rating, visibility, remix/full-definition/Lorebook-entry visibility, model recommendations, soundtrack and reader API-key permission are entered manually from this setup pack.