# Dragon Ball — Story — GoonPAI Studio Setup and Copy Pack

## Basic identity
**Name**
```text
Dragon Ball — Story
```
**Public tagline** (`char_tagline`, max 200 characters)
```text
An open-ended Dragon Ball story. Choose your character, continuity and path through a living martial-arts and cosmic world.
```
**Rating:** Safe · **Visibility:** Private
**Allow remixing:** OFF · **Show full definition publicly:** OFF · **Show Lorebook entries publicly:** OFF

## Bot-level tags
Add these selectable tags in this order. Story leaves the final two RPG-only slots unused.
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
```

## Look controls
Frame: Plain
Name font (`style_title`): Serif
Name colour (`style_title_color`): `#FFF7E8`
Accent (`style_accent`): `#F2A33A`
Accent 2 (`style_accent2`): `#65B6E5`
Shared stylesheet: `Bots/Dragon Ball/Chat Theme/DB.Chat Theme.css` (dark and light palettes). No wallpaper binary is packaged.
Creator's Notes typography: Georgia, serif; preserve styled HTML.

## Lorebook summary (`char_book_summary`, max 600 characters)
```text
Factual 101-entry Dragon Ball reference: original manga default, distinct Z/Kai/Super anime/manga, GT, DAIMA, films and games; Saiyans, Namekians, Earthlings, Frieza's species, Majin, androids, gods, ki, techniques, transformations, Dragon Balls, wishes, factions, locations and chronology. Character knowledge and ability ownership remain source-specific.
```
Length: 391 / 600 characters.

Attach only `Bots/Dragon Ball/Deployment Lorebooks/DB.Universal Lorebook.json` (101 entries). Do not attach the RPG System book to Story. If the source Universal book is attached, do not also load the embedded card copy.

## Trackers
Character Sheet: OFF
Bonds: ON
Scene / World: ON
People / Cast: ON
Choices: ON
Extra Sheet Entries, Custom Blocks and Starting Values: leave empty.

## Runtime model recommendations
Model 1: Kimi K3 / K3 (Moonshot) — `fta/kimi/k3`
Model 2: GLM 5.3 (Zhipu) — `fta/zai/glm-5.3`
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
