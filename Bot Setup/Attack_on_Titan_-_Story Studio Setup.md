# Attack on Titan — Story — GoonPAI Studio Setup and Copy Pack

## Basic identity
**Name**
```text
Attack on Titan — Story
```
**Public tagline** (`char_tagline`, maximum 200 characters)
```text
An open-ended Attack on Titan story. Choose your character, your era and your place in a world shaped by survival, conflict and consequence.
```
**Rating:** Safe · **Visibility:** Private  
**Allow remixing:** OFF · **Show full definition publicly:** OFF · **Show Lorebook entries publicly:** OFF

## Bot-level tags
Add these selectable tags in this order. Story leaves the final two RPG-only slots unused.
**Tags**
```text
action
adventure
drama
horror
mystery
scenario
slice-of-life
survival
anime
roleplay
```

## Look controls
Frame: Plain  
**Name font** (`style_title`): Serif  
Name colour (`style_title_color`): `#F8E8DF`  
Accent (`style_accent`): `#B88979`  
Accent 2 (`style_accent2`): `#79515A`  
Creator's Notes typography: Georgia, serif; preserve the full styled HTML.

**Franchise stylesheet:** Deferred until the final chat-theme phase. Do not add a placeholder or duplicate stylesheet now.

**Lorebook summary** (`char_book_summary`, maximum 600 characters)
```text
Factual 119-entry Attack on Titan reference: completed manga default, distinct anime/AU boundaries, Walls, districts, military branches, Marley, Titan biology, the Nine Titans, Paths, locations, characters and chronology. Lorebook entries are narrator reference only; player identity, knowledge, rank, equipment and power ownership remain source-specific.
```
Length: 354 / 600 characters.

Attach only this source Lorebook:
- `Bots/Attack on Titan/Deployment Lorebooks/AOT.Universal Lorebook.json` — 119 entries.

Do not attach the RPG System Lorebook to Story. When the source Universal book is attached, do not also load the embedded Character Book copy.

## Trackers
**Character Sheet**
```text
OFF
```  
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
SoundCloud only. leave blank until a suitable SoundCloud track has been verified and its actual page can be linked. Do not substitute Spotify, Apple Music, YouTube or another service.

## Reader-supplied API-key permission
Allow readers to use their own API key: ON. This is a Studio/account permission, not a V2 field. Never store API keys in the repository.

## Avatar
Leave blank until separately approved artwork is selected.

## Character Card V2 / Studio separation
The import JSON must omit `data.tags`, `data.character_book.description` and `data.extensions.goonpai`. Enter tagline, tags, summary, Look, trackers, privacy, model choices, theme song and API-key permission manually.

Never claim that a Studio-only setting has been applied unless you have verified it in Studio. Static package QA excludes live imports, Studio configuration, account permissions and runtime-model tests.
