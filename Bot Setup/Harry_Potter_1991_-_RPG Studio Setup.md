# Harry Potter 1991 — RPG — GoonPAI Studio Setup and Copy Pack

**Purpose:** manual Studio/account setup for this specific Character Card V2 bot. The values below are intended settings, not proof that the live platform has applied them.

## Basic identity

**Name**

```text
Harry Potter 1991 — RPG
```

**Public tagline** (`char_tagline`; maximum 200 characters)

```text
An always-on Harry Potter RPG set in 1991. Create your character, develop your abilities and shape your own path through the Wizarding World.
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
drama
fantasy
magical
scenario
adventure
comedy
action
historical
mystery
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
#E4CF9D
```

**Accent** (`style_accent`)

```text
#B18A55
```

**Accent 2** (`style_accent2`)

```text
#1C2C43
```

**Franchise chat stylesheet**

`Bots/Harry Potter/Chat Theme/HP.Chat Theme.css` is the single shared Harry Potter stylesheet for the 1991, 1890 and Hybrid Story/RPG bots. Do not create a separate CSS theme by timeline or mode. It is separate from the Studio Look controls and remains outside Character Card V2 and Lorebook JSON.

**Creator's Notes typography and presentation**

- Font: Georgia, serif.
- Preserve the full styled HTML already in the imported card's `creator_notes` field.
- Do not flatten, shorten or replace the existing dossier styling.
- The Creator's Notes HTML is separate from the Studio Look controls above.

## Lorebook summary and attachments

**Lorebook summary** (`char_book_summary`; maximum 600 characters)

```text
Period-safe RPG deployment: the 160-entry HP.1991 RPG System governs character creation, stats, abilities, spells, combat, progression, equipment, recovery, quests, relationships and continuity. Pair it with the 399-entry HP Universal Lorebook and 73-entry Original Timeline. The standalone alternative uses the 473-entry 1991 factual master instead of the two branched factual books.
```

**Alternative Lorebook summary — use this only with the standalone architecture**

```text
Period-safe standalone RPG deployment: the 160-entry HP.1991 RPG System governs character creation, stats, abilities, spells, combat, progression, equipment, recovery, quests, relationships and continuity. The 473-entry 1991 Standalone Master supplies the factual Wizarding World reference.
```

### Branched/source architecture

- `Bots/Harry Potter/Deployment Lorebooks/HP.1991 RPG System Lorebook.json` — 160 entries — Period-safe executable RPG mechanics for the non-hybrid 1991 campaign.
- `Bots/Harry Potter/Deployment Lorebooks/HP.Universal Lorebook.json` — 399 entries — Shared factual Wizarding World reference.
- `Bots/Harry Potter/Deployment Lorebooks/HP.Original Timeline (1991) Lorebook.json` — 73 entries — Original-continuity 1991 timeline.

### Standalone architecture — alternative, not additive

- `Bots/Harry Potter/Deployment Lorebooks/HP.1991 RPG System Lorebook.json` — 160 entries — Period-safe executable RPG mechanics.
- `Bots/Harry Potter/Standalone Master Lorebooks/HP.Original Timeline (1991) Standalone Master Lorebook.json` — 473 entries — Self-contained 1991 factual master; use instead of the two branched factual books.

**Attachment rule**

Choose exactly one factual-setting architecture: the branched list OR the standalone master. Do not attach both. The RPG System Lorebook remains attached in either RPG architecture.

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
https://soundcloud.com/tfrady/harry-potter-soundtrack-hedwigs-theme
```

**Track:** Harry Potter Soundtrack — Hedwig’s Theme  
**Artist / uploader:** SoundCloud upload by tfrady.

SoundCloud availability and playback permissions can change. The link above is the selected SoundCloud track reference.

## Reader-supplied API-key permission

**Allow readers to use their own API key: ON.** This is a Studio/account or reader-side permission, not a Character Card V2 field. Do not store API keys or secrets in the card, setup file or repository. Static project files cannot prove that the live account permission is applied.

## Avatar and image policy

Keep the Character Card V2 avatar/image field empty until separately approved artwork has been selected. Do not substitute AI-generated artwork unless explicitly requested. A franchise chat-theme background is separate from the bot avatar.

## Setting-specific configuration note

The 160-entry 1991 System source is generated from the current 1991 RPG card's isolated mechanics group and was checked for zero Ancient Magic or Ancient Mana references. Do not substitute the shared 185-entry HP RPG System.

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
