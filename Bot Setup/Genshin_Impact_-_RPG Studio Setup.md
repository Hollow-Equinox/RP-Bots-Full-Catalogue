# Genshin Impact — RPG — GoonPAI Studio Setup and Copy Pack

**Purpose:** manual Studio/account setup for this specific Character Card V2 bot. The values below are intended settings, not proof that the live platform has applied them.

## Basic identity

**Name**

```text
Genshin Impact — RPG
```

**Public tagline** (`char_tagline`; maximum 200 characters)

```text
An always-on Genshin Impact RPG. Build your character, master your abilities, and shape Teyvat through play.
```

**Rating**

```text
Safe
```

**Visibility**

```text
Private
```

**Allow remixing**

```text
OFF
```

**Show full definition publicly**

```text
OFF
```

**Show Lorebook entries publicly**

```text
OFF
```

## Bot-level tags

Add these actual selectable tags in this exact order. The final two available slots are reserved for RPG bots only; they must be `RPG` and `Game`. Story bots leave those two slots unused.

**Tags**

```text
slice-of-life
mystery
drama
fantasy
comedy
magical
anime
action
adventure
scenario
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
#FFF8EA
```

**Accent** (`style_accent`)

```text
#8B75D6
```

**Accent 2** (`style_accent2`)

```text
#72CBE8
```

**Franchise chat stylesheet**

`Bots/Genshin Impact/Chat Theme/GI.Chat Theme.css` is the single shared Genshin Impact stylesheet for its Story and RPG bots. It supplies dark and light palettes and remains separate from Character Card V2 imports and Lorebook JSON. The public theme repository contains the identical CSS copy. No background image binary is packaged; use only separately approved artwork with established redistribution rights.

**Creator's Notes typography and presentation**

- Font: Georgia, serif.
- Preserve the full styled HTML already in the imported card's `creator_notes` field.
- Do not flatten, shorten or replace the existing dossier styling.
- The Creator's Notes HTML is separate from the Studio Look controls above.

## Lorebook summary and attachments

**Lorebook summary** (`char_book_summary`; maximum 600 characters)

```text
Combined 423-entry deployment: the 164-entry Genshin RPG System governs character creation, stats, progression, elemental mechanics, combat, equipment, recovery, quests, NPCs and campaign state. The 259-entry Genshin Universal Lorebook supplies factual Teyvat setting, characters, factions, locations and chronology. Universal facts do not grant ability ownership.
```

### Branched/source architecture

- `Bots/Genshin Impact/Deployment Lorebooks/GI.RPG System Lorebook.json` — 164 entries — Executable RPG mechanics and canonical character state.
- `Bots/Genshin Impact/Deployment Lorebooks/GI.Universal Lorebook.json` — 259 entries — Factual Teyvat setting, character, faction, region and chronology reference.

**Attachment rule**

Attach only the listed factual setting book(s). Story bots do not receive an RPG System Lorebook; RPG mechanics remain in the separate RPG System Lorebook.

The Character Card V2 `character_book` is a merged portability snapshot. When using the separate source Lorebooks listed above, do not also load the card's embedded merged copy as a second copy. Keep the individual source books separate so identically named entries from different books are not collapsed.

## Trackers and Character Sheet

**Character Sheet (`tracker_sheet`)**

```text
ON
```

**Bonds (`tracker_bonds`)**

```text
ON
```

**Scene / World (`tracker_world`)**

```text
ON
```

**People / Cast (`tracker_cast`)**

```text
ON
```

**Choices (`tracker_choices`)**

```text
ON
```

**Extra Sheet Entries**

```text
Leave completely empty.
```

**Custom Blocks**

```text
Leave completely empty.
```

**Starting Values**

```text
Leave completely empty. Initialize from the active bot prompt, attached RPG System Lorebook where applicable, and the player's established persona/campaign state.
```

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

These are runtime model recommendations, not authoring tools or a claim of runtime testing.

## Theme song

**Theme song** (`char_song`; SoundCloud only)

```text
https://m.soundcloud.com/phirito/genshin-impact-original-soundtrack-combatdomain-theme-13-liyue-battle-theme-ii
```

**Track:** Genshin Impact OST — Liyue Battle Theme II  
**Artist / uploader:** Phirito upload; Genshin Impact soundtrack.

SoundCloud availability and playback permissions can change. The link above is the selected SoundCloud track reference.

## Reader-supplied API-key permission

**Allow readers to use their own API key: ON.** This is a Studio/account or reader-side permission, not a Character Card V2 field. Do not store API keys or secrets in the card, setup file or repository. Static project files cannot prove that the live account permission is applied.

## Avatar and image policy

Keep the Character Card V2 avatar/image field empty until separately approved artwork has been selected. Do not substitute AI-generated artwork unless explicitly requested. A franchise chat-theme background is separate from the bot avatar.

## Character Card V2 / Studio separation

The import JSON must omit all three Studio-only payloads:

- `data.tags`
- `data.character_book.description`
- the entire `data.extensions.goonpai` object

The tagline, public tags, Lorebook summary, Look values, trackers, rating, visibility, remix/full-definition/Lorebook-entry visibility, model recommendations, SoundCloud theme song and reader API-key permission are entered manually from this setup sheet.

Preserve standard Character Card V2 fields, the actual `character_book.entries` and their IDs, keys, secondary keys, tags, content and metadata, plus the ordinary `creator_notes` HTML and standard `depth_prompt` extension.

## Manual Studio entry checklist (not release QA)

- [ ] Name and tagline entered.
- [ ] Rating and Private visibility selected.
- [ ] Remixing, full-definition display and public Lorebook visibility are OFF.
- [ ] Bot-level tags added in the exact order above.
- [ ] Look controls match the palette.
- [ ] Creator's Notes preserve Georgia/serif styled HTML.
- [ ] Lorebook summary pasted and within 600 characters.
- [ ] Correct Lorebook source architecture attached; no duplicate merged card copy.
- [ ] Character Sheet and other trackers match the values above.
- [ ] Extra Sheet Entries, Custom Blocks and Starting Values remain empty.
- [ ] Recommended models and SoundCloud theme song selected.
- [ ] Reader-supplied API-key permission is intended ON.
- [ ] Avatar remains empty until approved artwork is chosen.

Static package QA does not include live GoonPAI imports, Studio configuration checks, reader/test-account checks, account permission tests or runtime model playtests. Never claim that a Studio-only setting has been applied or verified from this file alone.
