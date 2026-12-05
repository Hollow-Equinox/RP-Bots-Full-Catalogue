# Dragon Ball Universe — RPG Studio Setup Pack

**Bot name**

`Dragon Ball Universe — RPG`

**Public tagline** (enter manually; maximum 200 characters)

`An always-on Dragon Ball RPG. Train, master Ki techniques, develop your character and shape a continuity-aware campaign across martial-arts, Saiyan and cosmic adventures.`

**Rating:** Safe

**Visibility:** Private

**Allow remixing:** OFF

**Show full definition publicly:** OFF

**Show Lorebook entries publicly:** OFF

## Bot-level tags

Activate the following selectable tags manually, in this exact order. The final two reserved slots for RPG bots must be `RPG` and `Game`.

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
`RPG`
`Game`

## Look controls

**Frame:** Plain

**Name font** (`style_title`): Serif

**Name colour** (`style_title_color`): `#FFF4E8`

**Accent** (`style_accent`): `#E39B2E`

**Accent 2** (`style_accent2`): `#387EC0`

**Franchise chat stylesheet:** deferred. One shared Dragon Ball CSS theme will be created for Story and RPG after all franchise bots are complete; chat themes remain last.

**Creator's Notes typography:** Georgia, serif. Preserve the full styled HTML already in the imported card's `creator_notes` field.

## Lorebooks and summaries

Attach exactly these two separate source Lorebooks:

**1. DB.RPG System Lorebook — 158?**

Manual summary (maximum 600 characters):

`Complete Dragon Ball RPG mechanics authority. Preserves the catalogue's Tier/Level, Aptitude, Skill, Mastery, action-resolution, combat, damage, inventory and progression formulas, with Dragon Ball rules for Ki access, Ki/Stamina separation, techniques, transformations, species, divine Ki, magic, androids, fusion, wishes and training. Non-Ki users default to Ki 0/0 (N/A); Mana is optional for magic only. System Shop and dungeons are off by default.`

**2. DB.Universal Lorebook — 202 entries**

Manual summary (maximum 600 characters):

`Manga-first Dragon Ball factual reference with 202 entries. The original manga is foundational; Super manga is the default post-manga continuation only when no other source is selected. Covers cosmology, Dragon Balls, Ki, species, characters, factions, locations, techniques, transformations and arcs. Super anime, DAIMA, GT, films and games remain distinct. This book is factual context, not mechanics.`

**Attachment rule**

The actual Studio RPG deployment has exactly two source attachments: `DB.RPG System Lorebook.json` and `DB.Universal Lorebook.json`.

The imported Character Card V2 contains a 361-entry combined portability snapshot because V2 supports one embedded Character Book. Do not load that embedded snapshot as a third Lorebook when the two separate source books are attached. Do not attach Generic RPG System or another franchise's mechanics.

## Character Sheet and RPG Story Tracker

**Character Sheet (`tracker_sheet`):** ON

**Bonds (`tracker_bonds`):** ON

**Scene / World (`tracker_world`):** ON

**People / Cast (`tracker_cast`):** ON

**Choices (`tracker_choices`):** ON

**Extra Sheet Entries:** leave completely empty.

**Custom Blocks:** leave completely empty.

**Starting Values:** leave completely empty. Initialize from the active bot prompt, attached RPG System Lorebook, selected canon profile or the player's established persona/campaign state.

Use the existing shared RPG Character Sheet and Story Tracker configuration unchanged. Do not add Dragon Ball-specific custom fields, duplicate trackers or extra resource bars. Ki is tracked only for established Ki users; Stamina remains separate. Mana is N/A unless an actual magical source applies.

## Runtime model recommendations

**Recommended Model 1:** GLM 5.3 (Zhipu) — `fta/zai/glm-5.3`

**Recommended Model 2:** Kimi K3 (Moonshot) — `fta/kimi/k3`

Choose the strongest available long-context instruction-following model in Studio, prioritising rule adherence, state tracking, arithmetic consistency and long-context recall. These are catalogue recommendations, not a claim that the account's live model list or availability has been checked.

## Theme song

**Theme song (`char_song`):** leave blank for Model 1. No Dragon Ball track has been approved for the shared catalogue setup; do not assume a soundtrack is included.

## Reader-supplied API-key permission

**Allow readers to use their own API key:** ON. This is a Studio/account or reader-side permission, not a Character Card V2 field. Do not store API keys or secrets in the card or repository.

## Character Card V2 / Studio separation

Keep Studio-only fields out of the import JSON:

- `data.tags`
- `data.character_book.description`
- the entire `data.extensions.goonpai` object

The tagline, tags, Lorebook summaries, Look controls, trackers, rating, visibility, remix/full-definition/Lorebook-entry visibility, model recommendations, soundtrack and reader API-key permission are entered manually from this setup pack.