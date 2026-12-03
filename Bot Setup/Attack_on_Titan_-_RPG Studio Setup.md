# Attack on Titan — RPG — GoonPAI Studio Setup and Copy Pack

## Basic identity
**Name**
```text
Attack on Titan — RPG
```
**Public tagline** (`char_tagline`, maximum 200 characters)
```text
An always-on Attack on Titan RPG. Build your character, survive, train and shape a living world of Titans, military duty and human conflict.
```
**Rating:** Safe · **Visibility:** Private  
**Allow remixing:** OFF · **Show full definition publicly:** OFF · **Show Lorebook entries publicly:** OFF

## Bot-level tags
Add these in this exact order. The final two slots are reserved for RPG and Game.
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
RPG
Game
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
Combined 256-entry deployment: the 148-entry AOT RPG System governs character creation, progression, Health/Stamina, human abilities and skills, action resolution, injuries, ODM operation, finite supplies, military roles, quests and the mandatory four-part Section 20 footer. The 108-entry Universal Lorebook supplies factual continuity, Titans, factions, locations and chronology. No universal Mana/Ki or automatic Titan inheritance.
```
Length: 433 / 600 characters.

Attach both source Lorebooks separately:
- `Bots/Attack on Titan/Deployment Lorebooks/AOT.RPG System Lorebook.json` — 148 entries.
- `Bots/Attack on Titan/Deployment Lorebooks/AOT.Universal Lorebook.json` — 108 entries.

Do not also attach the 236-entry merged Character Book portability snapshot as a third copy.

## Trackers
**Character Sheet**
```text
ON
```  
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
SoundCloud only. leave blank until a suitable SoundCloud track has been verified and its actual page can be linked. Do not substitute Spotify, Apple Music, YouTube or another service.

## Reader-supplied API-key permission
Allow readers to use their own API key: ON. This is a Studio/account permission, not a V2 field. Never store API keys in the repository.

## Avatar
Leave blank until separately approved artwork is selected.

## Character Card V2 / Studio separation
The import JSON must omit `data.tags`, `data.character_book.description` and `data.extensions.goonpai`. Enter tagline, tags, summary, Look, trackers, privacy, model choices, theme song and API-key permission manually.

Never claim that a Studio-only setting has been applied unless you have verified it in Studio. Static package QA excludes live imports, Studio configuration, account permissions and runtime-model tests.
