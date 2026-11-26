# Genshin Impact — GoonPAI Studio Setup and Copy Pack

This is the manual Studio copy pack for both Genshin bots. The Character Card V2 exports intentionally omit the public tagline, top-level tags, Lorebook summary, and Studio-specific metadata. Do not add `data.tags`, `data.character_book.description`, or `data.extensions.goonpai` to either import JSON. Enter those values in GoonPAI Studio after importing.

The Story and RPG bots share one factual setting reference. Only the RPG bot receives the separate mechanics-bearing System Lorebook. The current factual reference boundary is Version 7.2 (4 November 2026); campaign periods remain user-selected.

## Genshin Impact — Story

### Basics

**Name**
```text
Genshin Impact — Story
```

**Tagline** (`char_tagline`, maximum 200 characters)
```text
Open-ended, character-driven Genshin Impact Story Mode. Explore Teyvat, choose your path, and let the world respond.
```

**Rating:** Safe / general audience  
**Visibility:** Private  
**Remixing:** OFF  
**Show full definition:** OFF  
**Show Lorebook entries publicly:** OFF

**Tags — add these ten selectable tags in this order; leave the final two RPG-reserved slots empty:**
```text
action
adventure
comedy
drama
fantasy
magical
mystery
scenario
slice-of-life
anime
```

### Look and typography

- **Name font** (`style_title`): Serif
- **Name colour** (`style_title_color`): `#FFF8E8`
- **Accent** (`style_accent`): `#5D8FC7`
- **Accent 2** (`style_accent2`): `#D5A34B`
- **Creator's Notes font:** Georgia, serif
- **Creator's Notes presentation:** preserve the blue, parchment, and gold dossier, gradients, borders, and Georgia typography from the imported HTML.
- **Avatar:** keep empty until a selected existing artwork image is uploaded separately.

### Lorebook

**Attach exactly one Lorebook:**
- `Genshin Universal Lorebook` — 130 entries.

**Lorebook summary** (`char_book_summary`, maximum 600 characters)
```text
Factual Teyvat reference with 130 entries covering the Seven Nations, Nod-Krai, Snezhnaya, seven elements, Visions, Archons, Gnoses, ancient history, Khaenri'ah, the Cataclysm, factions, institutions, named characters, regions, creatures, and timeline boundaries. The current reference reaches Version 7.2; each campaign's date and quest progress remain user-selected.
```

This is a Studio-only field. Keep public Lorebook-entry visibility OFF. The Universal Lorebook contains factual setting material, not RPG mechanics.

### Trackers and Character Sheet

- Character Sheet (`tracker_sheet`) — **OFF**
- Bonds (`tracker_bonds`) — **ON**
- Scene/World (`tracker_world`) — **ON**
- People/Cast (`tracker_cast`) — **ON**
- Choices (`tracker_choices`) — **ON**
- Extra Sheet Entries — empty
- Custom Blocks — empty
- Starting Values — empty

### Extras

**Recommended models:**
1. Kimi K3 / K3 (Moonshot) — `fta/kimi/k3`
2. GLM 5.3 (Zhipu) — `fta/zai/glm-5.3`

**Theme song** (`char_song`, SoundCloud only)
```text
https://soundcloud.com/goldielou2/genshin-impact-ost-main-theme
```
Title: Genshin Impact OST — Main Theme  
Composer: Yu-Peng Chen  
Performer: London Philharmonic Orchestra  
SoundCloud uploader: Goldielou

---

## Genshin Impact — RPG

### Basics

**Name**
```text
Genshin Impact — RPG
```

**Tagline** (`char_tagline`, maximum 200 characters)
```text
An always-on Genshin Impact RPG. Build your character, master your abilities, and shape Teyvat through play.
```

**Rating:** Safe / general audience  
**Visibility:** Private  
**Remixing:** OFF  
**Show full definition:** OFF  
**Show Lorebook entries publicly:** OFF

**Tags — add these twelve selectable tags in this order; RPG and Game occupy the final two positions:**
```text
action
adventure
comedy
drama
fantasy
magical
mystery
scenario
slice-of-life
anime
RPG
Game
```

### Look and typography

- **Name font** (`style_title`): Serif
- **Name colour** (`style_title_color`): `#FFF8EA`
- **Accent** (`style_accent`): `#8B75D6`
- **Accent 2** (`style_accent2`): `#72CBE8`
- **Creator's Notes font:** Georgia, serif
- **Creator's Notes presentation:** preserve the dark twilight-blue, violet, and ice-blue tactical dossier and inline HTML styling.
- **Avatar:** keep empty until a selected existing artwork image is uploaded separately.

### Lorebook

**Attach exactly two Lorebooks:**
1. `Genshin Impact RPG System Lorebook` — 164 entries.
2. `Genshin Universal Lorebook` — 130 entries.

**Lorebook summary** (`char_book_summary`, maximum 600 characters)
```text
Combined RPG deployment reference with 294 entries across two books: the 164-entry Genshin Impact RPG System Lorebook governs character creation, Stats, progression, abilities, elemental mechanics, combat, equipment, recovery, quests, NPCs, and campaign state; the 130-entry Genshin Universal Lorebook supplies factual Teyvat setting, characters, factions, locations, and chronology. Both books must be attached; the Universal book does not grant ability ownership.
```

Both books must be attached. The RPG System governs mechanics; the Universal book provides factual setting reference and does not grant Visions, abilities, weapons, or relationships.

### Trackers and Character Sheet

- Character Sheet (`tracker_sheet`) — **ON**
- Bonds (`tracker_bonds`) — **ON**
- Scene/World (`tracker_world`) — **ON**
- People/Cast (`tracker_cast`) — **ON**
- Choices (`tracker_choices`) — **ON**
- Extra Sheet Entries — empty
- Custom Blocks — empty
- Starting Values — empty

The System Lorebook maintains the canonical RPG state. Do not duplicate its fields in custom sheet entries.

### Extras

**Recommended models:**
1. GLM 5.3 (Zhipu) — `fta/zai/glm-5.3`
2. Kimi K3 / K3 (Moonshot) — `fta/kimi/k3`

**Theme song** (`char_song`, SoundCloud only)
```text
https://soundcloud.com/phirito/genshin-impact-original-soundtrack-combatdomain-theme-13-liyue-battle-theme-ii
```
Title: Genshin Impact OST — Liyue Battle Theme II  
SoundCloud uploader: Phirito

---

## Shared settings

**Allow readers to use their own API key: ON.** This is a Studio/account or reader-side permission, not a Character Card V2 field. Enable the actual reader-own-key control where available and verify with a test account. Never place secrets in bot files.

**Avatar/image policy:** Both card exports intentionally leave the avatar empty. Use existing sourced Genshin artwork only; do not substitute AI-generated art or unapproved wallpapers. Separate existing-artwork candidates are recorded in the Project Manifest. Neither image binary is packaged yet; select the preferred image and upload it separately. Do not add a standalone source-note Markdown file.

## Import and Studio verification checklist

- [ ] `data.tags` is absent from both import JSONs; add top-level tags manually.
- [ ] `data.character_book.description` is absent; enter the correct Studio summary.
- [ ] `data.extensions.goonpai` is absent from both cards.
- [ ] Tagline is populated in `char_tagline`.
- [ ] Tags are added in the specified order and count.
- [ ] Name font and both accent colours match the selected palette.
- [ ] Creator's Notes retain their full Georgia/serif HTML styling.
- [ ] Correct SoundCloud track is selected.
- [ ] Recommended models appear as intended selectable options.
- [ ] Lorebook summary is populated and within 600 characters.
- [ ] Story: attach only Genshin Universal Lorebook.
- [ ] RPG: attach Genshin Impact RPG System Lorebook and Genshin Universal Lorebook.
- [ ] Public Lorebook entries remain OFF.
- [ ] Story: Character Sheet OFF and other four trackers ON. RPG: all five trackers ON.
- [ ] Extra Sheet Entries, Custom Blocks, and Starting Values are empty for both.
- [ ] Reader-supplied API-key access is ON and tested separately.
- [ ] Avatars remain empty until approved artwork is selected.
- [ ] All nine greetings are distinct, end with a player-facing opening outside dialogue, and AG9 is a genuine blank-slate start.

A JSON parse or repository QA pass does not prove any Studio control was applied. Only live Studio inspection can verify those settings.