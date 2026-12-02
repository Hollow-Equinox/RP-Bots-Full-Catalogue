# Marvel — RPG — GoonPAI Studio Setup and Copy Pack

**Purpose:** manual Studio/account setup for this Character Card V2 bot. Values below are intended settings, not proof that the live platform has applied them.

## Basic identity

**Name**
```text
Marvel — RPG
```

**Public tagline** (`char_tagline`; maximum 200 characters)
```text
An always-on Marvel RPG. Build a character, develop distinct powers and shape the Marvel universe through play.
```

**Rating**
```text
Safe
```

**Visibility**
```text
Private
```

**Allow remixing:** OFF  
**Show full definition publicly:** OFF  
**Show Lorebook entries publicly:** OFF

## Bot-level tags

Add these actual selectable tags in this exact order. The final two available slots are reserved for RPG bots only and must be RPG and Game.

```text
action
adventure
comedy
drama
mystery
scenario
slice-of-life
school
superhero
anime
RPG
Game
```

## Look controls

**Frame**
```text
Plain
```

**Name font** (`style_title`)
```text
Serif
```

**Name colour** (`style_title_color`)
```text
#FFF6F3
```

**Accent** (`style_accent`)
```text
#B53042
```

**Accent 2** (`style_accent2`)
```text
#D9B46C
```

**Franchise chat stylesheet**

`Bots/Marvel/Chat Theme/MAR.Chat Theme.css` is the single shared Marvel stylesheet for Story and RPG. It provides dark and light palettes and is separate from Character Card V2 imports and Lorebook JSON. No background image binary is packaged; use only separately approved artwork with established redistribution rights.

**Creator's Notes typography**
- Font: Georgia, serif.
- Preserve the full styled HTML in the imported card's `creator_notes` field.
- Do not flatten, shorten or replace the HTML with plain text.
- Creator's Notes HTML is separate from the Studio Look controls.

## Lorebook summary and attachments

**Lorebook summary** (`char_book_summary`; maximum 600 characters)

```text
Combined 225-entry deployment: the 148-entry Marvel RPG System governs character creation, progression, powers, source-specific resources, action resolution, combat, equipment, recovery, NPCs and campaign state. The 77-entry Universal Lorebook provides factual Marvel continuity, heroes, factions, locations and chronology. Neither book grants powers, items or knowledge automatically.
```

Character summary length: 385 / 600 characters.

### Source architecture

- `Bots/Marvel/Deployment Lorebooks/MAR.RPG System Lorebook.json` — 148 entries — executable RPG mechanics and Marvel-specific power/resource boundaries.
- `Bots/Marvel/Deployment Lorebooks/MAR.Universal Lorebook.json` — 77 entries — factual Marvel continuity, characters, groups, locations and chronology.

**Attachment rule**

Attach both source books listed above. Do not add the merged Character Card V2 book as another third source. Keep the two Lorebooks separate so their independent entries and source metadata are preserved.

## Trackers and Character Sheet

**Character Sheet (`tracker_sheet`):** ON  
**Bonds (`tracker_bonds`):** ON  
**Scene / World (`tracker_world`):** ON  
**People / Cast (`tracker_cast`):** ON  
**Choices (`tracker_choices`):** ON

**Extra Sheet Entries:** leave completely empty.  
**Custom Blocks:** leave completely empty.  
**Starting Values:** leave completely empty. Initialize from the bot prompt, attached RPG System Lorebook and confirmed player persona/campaign state.

## Runtime model recommendations

**Recommended Model 1**
```text
GLM 5.3 (Zhipu)
fta/zai/glm-5.3
```

**Recommended Model 2**
```text
Kimi K3 / K3 (Moonshot)
fta/kimi/k3
```

These are runtime recommendations, not authoring tools or a claim of runtime testing.

## Theme song

**Theme song (`char_song`; SoundCloud only):** leave blank until a suitable SoundCloud track has been verified. Do not substitute YouTube, Spotify or an unverified URL. Do not substitute Spotify, Apple Music, YouTube.

## Reader-supplied API-key permission

**Allow readers to use their own API key: ON.** This is a Studio/account or reader-side permission, not a Character Card V2 field. Do not store API keys or secrets in the card, setup file or repository. Static project files cannot prove the live permission is applied.

## Avatar and image policy

Keep the Character Card V2 avatar/image field empty until separately approved artwork has been selected. Do not substitute AI-generated artwork unless explicitly requested. A franchise chat-theme stylesheet is separate from the bot avatar.

## Character Card V2 / Studio separation

The import JSON must omit all three Studio-only payloads:
- `data.tags`
- `data.character_book.description`
- the entire `data.extensions.goonpai` object

Tagline, public tags, Lorebook summary, Look values, trackers, rating, visibility, remix/full-definition/Lorebook-entry visibility, model recommendations, SoundCloud theme song and reader API-key permission are entered manually from this setup sheet.

## Manual Studio entry checklist (not release QA)

- [ ] Name and tagline entered.
- [ ] Rating and Private visibility selected.
- [ ] Remixing, full-definition display and public Lorebook visibility are OFF.
- [ ] Bot-level tags added in the exact order above.
- [ ] Look controls match the palette.
- [ ] Creator's Notes preserve Georgia/serif styled HTML.
- [ ] Lorebook summary pasted and within 600 characters.
- [ ] Both source Lorebooks attached separately; no duplicate embedded copy.
- [ ] All five trackers ON.
- [ ] Extra Sheet Entries, Custom Blocks and Starting Values remain empty.
- [ ] Recommended models selected.
- [ ] Theme song remains blank until an appropriate SoundCloud source is verified.
- [ ] Reader-supplied API-key permission is intended ON.
- [ ] Avatar remains empty until approved artwork is chosen.

Static package QA does not include live GoonPAI imports, Studio configuration checks, reader/test-account checks, account permission tests or runtime model playtests. Never claim that a Studio-only setting has been applied or verified from this file alone.
