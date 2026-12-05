# Marvel Universe — Story Studio Setup Pack

**Bot name**

`Marvel Universe — Story`

**Public tagline** (enter manually; maximum 200 characters)

`An open-world Marvel Comics story simulator. Create an original character or play a canon character, choose your era, and let your choices shape a living superhero universe.`

**Rating:** Safe

**Visibility:** Private

**Allow remixing:** OFF

**Show full definition publicly:** OFF

**Show Lorebook entries publicly:** OFF

## Bot-level tags

Activate the following selectable tags manually, in this order. Story bots use no RPG/Game reserved slots.

`action`
`adventure`
`drama`
`mystery`
`scenario`
`slice-of-life`
`superhero`
`comics`
`science-fiction`
`multiverse`

## Look controls

**Frame:** Plain

**Name font** (`style_title`): Serif

**Name colour** (`style_title_color`): `#F4EEE8`

**Accent** (`style_accent`): `#B83232`

**Accent 2** (`style_accent2`): `#C9A35B`

**Franchise chat stylesheet:** deferred. One shared Marvel CSS theme will be created for both modes after the remaining franchise bots are completed; chat themes remain last.

**Creator's Notes typography:** Georgia, serif. Preserve the full styled HTML already in the imported card's `creator_notes` field. Do not flatten or replace the dossier styling.

## Lorebook and summary

**Source Lorebook:** `Bots/Marvel/Deployment Lorebooks/Marvel.Universal Lorebook.json` — 261 entries.

**Manual Lorebook summary** (maximum 600 characters)

`Comics-first Marvel factual reference with 261 entries. Earth-616 is the default only when the campaign does not select another continuity. Covers characters, teams, institutions, locations, species, power origins, artefacts and event chronology. Later-era, alternate-Earth and adaptation facts remain separate. This book is factual reference and does not grant powers or force canon events.`

The Character Card V2 includes a 261-entry embedded portability snapshot. Use either the embedded copy or the standalone source Lorebook as the active Story attachment, not both at once.

## Character Sheet and Story Tracker

**Character Sheet (`tracker_sheet`):** OFF

**Bonds (`tracker_bonds`):** ON

**Scene / World (`tracker_world`):** ON

**People / Cast (`tracker_cast`):** ON

**Choices (`tracker_choices`):** ON

**Extra Sheet Entries:** leave completely empty.

**Custom Blocks:** leave completely empty.

**Starting Values:** leave completely empty.

Use the same shared Story Tracker fields as the existing catalogue bots. Do not add Marvel-specific tracker entries.

## Runtime model recommendations

**Recommended Model 1:** GLM 5.3 (Zhipu) — `fta/zai/glm-5.3`

**Recommended Model 2:** Kimi K3 (Moonshot) — `fta/kimi/k3`

Choose the best available high-context instruction-following model in Studio. These are catalogue recommendations, not a claim that the account's live model list or availability has been checked.

## Theme song

**Theme song (`char_song`):** leave blank for Model 1. No comics-first Marvel track has been approved; do not substitute an MCU soundtrack by assumption.

## Reader-supplied API-key permission

**Allow readers to use their own API key:** ON. This is a Studio/account or reader-side permission, not a Character Card V2 field. Do not store API keys or secrets in the card or repository.

## Character Card V2 / Studio separation

Keep Studio-only fields out of the import JSON:

- `data.tags`
- `data.character_book.description`
- the entire `data.extensions.goonpai` object

The tagline, tags, Lorebook summary, Look controls, trackers, rating, visibility, remix/full-definition/Lorebook-entry visibility, model recommendations, soundtrack and reader API-key permission are entered manually from this setup pack.