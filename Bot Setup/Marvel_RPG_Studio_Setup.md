# Marvel Universe — RPG Studio Setup Pack

**Bot name**

`Marvel Universe — RPG`

**Public tagline** (enter manually; maximum 200 characters)

`An always-on Marvel RPG. Build a hero or play a canon character, track source-specific powers and progression, and shape a continuity-aware campaign through consequential choices.`

**Rating:** Safe

**Visibility:** Private

**Allow remixing:** OFF

**Show full definition publicly:** OFF

**Show Lorebook entries publicly:** OFF

## Bot-level tags

Activate the following selectable tags manually, in this exact order. The final two reserved slots for RPG bots must be `RPG` and `Game`.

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
`RPG`
`Game`

## Look controls

**Frame:** Plain

**Name font** (`style_title`): Serif

**Name colour** (`style_title_color`): `#F4EEE8`

**Accent** (`style_accent`): `#B83232`

**Accent 2** (`style_accent2`): `#C9A35B`

**Franchise chat stylesheet:** deferred. One shared Marvel CSS theme will be created for Story and RPG after all franchise bots are completed; chat themes remain last.

**Creator's Notes typography:** Georgia, serif. Preserve the full styled HTML already in the imported card's `creator_notes` field.

## Lorebooks and summaries

Attach exactly these two separate source Lorebooks:

**1. Marvel.RPG System Lorebook — 166 entries**

Manual summary (maximum 600 characters):

`Complete Marvel RPG mechanics authority. Preserves the catalogue's Tier/Level, Aptitude, Skill, Mastery, action-resolution, combat, damage, inventory and progression formulas, with Marvel-specific rules for power sources, Mana eligibility, technology, gamma, mutants, mysticism, cosmic effects, symbiotes, teams, law and continuity. Non-mystics default to Mana 0/0 (N/A). System Shop, currencies and dungeons are off by default.`

**2. Marvel.Universal Lorebook — 261 entries**

Manual summary (maximum 600 characters):

`Comics-first Marvel factual reference with 261 entries. Earth-616 is the default only when no other continuity is chosen. Covers characters, teams, organisations, locations, species, power origins, artefacts and event chronology. Alternate Earths, MCU, animation, games and different campaign periods remain separate. This book supplies factual context, not RPG mechanics.`

**Attachment rule**

The actual Studio RPG deployment has exactly two source attachments: `Marvel.RPG System Lorebook.json` and `Marvel.Universal Lorebook.json`.

The imported Character Card V2 contains a 427-entry combined portability snapshot because V2 supports one embedded Character Book. Do not load that embedded snapshot as a third Lorebook when the two separate source books are attached. Do not attach Generic RPG System or another franchise's mechanics.

## Character Sheet and RPG Story Tracker

**Character Sheet (`tracker_sheet`):** ON

**Bonds (`tracker_bonds`):** ON

**Scene / World (`tracker_world`):** ON

**People / Cast (`tracker_cast`):** ON

**Choices (`tracker_choices`):** ON

**Extra Sheet Entries:** leave completely empty.

**Custom Blocks:** leave completely empty.

**Starting Values:** leave completely empty. Initialize from the active bot prompt, attached RPG System Lorebook, selected canon profile or the player's established persona/campaign state.

Use the existing shared RPG Character Sheet and Story Tracker configuration unchanged. Do not add Marvel-specific custom fields, duplicate trackers or extra resource bars. Mana remains 0/0 (N/A) for non-mystics and is meaningful only when the character's actual mystical source and campaign define a pool.

## Runtime model recommendations

**Recommended Model 1:** GLM 5.3 (Zhipu) — `fta/zai/glm-5.3`

**Recommended Model 2:** Kimi K3 (Moonshot) — `fta/kimi/k3`

Choose the strongest available long-context instruction-following model in Studio, prioritising rule adherence, state tracking, arithmetic consistency and long-context recall. These are catalogue recommendations, not a claim that the account's live model list or availability has been checked.

## Theme song

**Theme song (`char_song`):** leave blank for Model 1. No comics-first Marvel track has been approved; do not substitute an MCU soundtrack by assumption.

## Reader-supplied API-key permission

**Allow readers to use their own API key:** ON. This is a Studio/account or reader-side permission, not a Character Card V2 field. Do not store API keys or secrets in the card or repository.

## Character Card V2 / Studio separation

Keep Studio-only fields out of the import JSON:

- `data.tags`
- `data.character_book.description`
- the entire `data.extensions.goonpai` object

The tagline, tags, Lorebook summaries, Look controls, trackers, rating, visibility, remix/full-definition/Lorebook-entry visibility, model recommendations, soundtrack and reader API-key permission are entered manually from this setup pack.