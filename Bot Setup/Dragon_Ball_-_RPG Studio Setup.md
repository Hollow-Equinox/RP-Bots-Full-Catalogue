# Dragon Ball — RPG — GoonPAI Studio Setup and Copy Pack

## Basic identity
**Name**
```text
Dragon Ball — RPG
```
**Public tagline** (`char_tagline`, max 200 characters)
```text
An always-on Dragon Ball RPG. Train, fight, master techniques and shape your own path through the Dragon Ball world.
```
**Rating:** Safe · **Visibility:** Private
**Allow remixing:** OFF · **Show full definition publicly:** OFF · **Show Lorebook entries publicly:** OFF

## Bot-level tags
The final two slots are reserved for RPG and Game.
```text
scenario
action
adventure
drama
comedy
mystery
slice-of-life
martial-arts
fantasy
anime
RPG
Game
```

## Look controls
Frame: Plain
Name font (`style_title`): Serif
Name colour (`style_title_color`): `#FFF7E8`
Accent (`style_accent`): `#D99022`
Accent 2 (`style_accent2`): `#F2C94C`
Shared stylesheet: `Bots/Dragon Ball/Chat Theme/DB.Chat Theme.css` (dark and light palettes). No wallpaper binary is packaged.
Creator's Notes typography: Georgia, serif; preserve styled HTML.

## Lorebook summary (`char_book_summary`, max 600 characters)
```text
Combined 249-entry deployment: the 148-entry Dragon Ball RPG System governs character creation, progression, source-specific Ki/resources, techniques, transformations, combat, fusion, wishes, equipment and campaign state. The 101-entry Universal Lorebook provides factual continuities, species, characters, factions, locations and chronology. No universal Ki pool or automatic ability ownership.
```
Length: 378 / 600 characters.

Attach both source books separately:
- `Bots/Dragon Ball/Deployment Lorebooks/DB.RPG System Lorebook.json` — 148 entries.
- `Bots/Dragon Ball/Deployment Lorebooks/DB.Universal Lorebook.json` — 101 entries.

Do not also attach the 249-entry merged Character Card V2 portability snapshot as a third copy.

## Trackers
Character Sheet: ON
Bonds: ON
Scene / World: ON
People / Cast: ON
Choices: ON
Extra Sheet Entries, Custom Blocks and Starting Values: leave empty.

## Runtime model recommendations
Model 1: GLM 5.3 (Zhipu) — `fta/zai/glm-5.3`
Model 2: Kimi K3 / K3 (Moonshot) — `fta/kimi/k3`
Recommendations only; no runtime test is claimed.

## Theme song
SoundCloud only. Leave blank until a suitable track and actual SoundCloud page have been verified. Do not substitute Spotify, Apple Music or YouTube.

## Reader-supplied API-key permission
Allow readers to use their own API key: ON. This is a Studio/account permission, not a V2 field. Never store API keys in the repository.

## Avatar
Leave blank until separately approved artwork is selected.

## Character Card V2 / Studio separation
The import JSON must omit `data.tags`, `data.character_book.description` and `data.extensions.goonpai`. Enter the tagline, tags, summary, Look, trackers, privacy, model choices, theme song and API-key permission manually.

Static package QA excludes live imports, Studio configuration, account permissions and runtime-model tests.
