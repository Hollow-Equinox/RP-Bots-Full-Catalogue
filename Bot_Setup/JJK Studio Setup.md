# Jujutsu Kaisen — GoonPAI Studio Setup and Copy Pack

This is the **manual Studio copy pack** for both JJK bots. The Character Card V2 import JSONs intentionally exclude the public tagline, bot-level tags, Lorebook summary, and all GoonPAI-specific Studio metadata. They do **not** contain `data.tags`, `data.character_book.description`, or `data.extensions.goonpai`. After importing, enter the values below directly in GoonPAI Studio.

The standard `creator_notes` field contains the styled HTML dossier. That HTML controls Creator's Notes only; it does not set the separate Studio Look controls. Keep the avatar/image field empty until an image is selected separately.

## Jujutsu Kaisen — Story

### Basics

**Name**
```text
Jujutsu Kaisen — Story
```

**Tagline** (`char_tagline`; maximum 200 characters)
```text
Open-ended, character-driven Jujutsu Kaisen Story Mode. Explore jujutsu society and let the world respond to your choices.
```

**Recommended rating:** Mature (violence, injury, horror themes, and death are part of the source setting; no sexual content is required by the bot).  
**Visibility:** Private  
**Remixing:** OFF  
**Show full definition:** OFF  
**Show Lorebook entries publicly:** OFF

**Tags — add these nine known selectable tags in this order; leave the remaining Story tag slot unused rather than substituting an unrelated category:**
```text
action
adventure
comedy
drama
mystery
scenario
slice-of-life
school
anime
```

### Look and typography

- **Name font** (`style_title`): Serif
- **Name colour** (`style_title_color`): `#F5F0F7`
- **Accent** (`style_accent`): `#A98CEB`
- **Accent 2** (`style_accent2`): `#D85B72`
- **Creator's Notes font:** Georgia, serif (already specified by imported HTML in `creator_notes`)
- **Creator's Notes presentation:** preserve the dark purple/black/rose HTML dossier, Georgia typography, borders, grid panels, and spacing.
- **Avatar/frame:** leave the picture empty until an approved image is selected separately.

### Lorebook

**Attach exactly one Lorebook:**
- `JJK Universal Lorebook`

**Lorebook summary** (`char_book_summary`; maximum 600 characters)
```text
Factual Jujutsu Kaisen setting reference with 117 entries covering Cursed Energy and Cursed Spirits, sorcerer grades and jujutsu society, Tokyo and Kyoto Jujutsu High, the Three Great Sorcerer Families, named characters and techniques, barriers, Cursed Tools and Objects, Jujutsu Kaisen 0, the 2006 Hidden Inventory era, the 2018 manga timeline, Shibuya, the Culling Game, and the separate 2086 Jujutsu Kaisen Modulo future branch. Campaign-date knowledge boundaries are explicit.
```

This summary is a Studio field only. It is deliberately absent from the import JSON. Keep **Show Lorebook entries publicly** OFF; the summary and actual entry contents have separate visibility controls.

### Trackers and Character Sheet

Use the same tracker configuration as the existing Story bots:

- Character Sheet (`tracker_sheet`) — **OFF**
- Bonds (`tracker_bonds`) — **ON**
- Scene/World (`tracker_world`) — **ON**
- People/Cast (`tracker_cast`) — **ON**
- Choices (`tracker_choices`) — **ON**

Keep **Extra Sheet Entries**, **Custom Blocks**, and **Starting Values** completely empty. This is conventional Story Mode and does not use an RPG Character Sheet or RPG mechanics.

### Extras

**Recommended models**:
1. Kimi K3 / K3 (Moonshot) — `fta/kimi/k3`
2. GLM 5.3 (Zhipu) — `fta/zai/glm-5.3`

**Theme song** (`char_song`; SoundCloud only)
```text
https://m.soundcloud.com/dlo-snipe/jujutsu-kaisen-op-1-lo-fi-kaikai-kitan-evedlosnipe
```
Title: Jujutsu Kaisen OP 1 Lo-Fi — Kaikai Kitan (Eve)  
Uploader: DLoSnipe.

---

## Jujutsu Kaisen — RPG

### Basics

**Name**
```text
Jujutsu Kaisen — RPG
```

**Tagline** (`char_tagline`; maximum 200 characters)
```text
An always-on Jujutsu Kaisen RPG. Develop your jujutsu, master Cursed Energy, and shape the world through play.
```

**Recommended rating:** Mature (violence, injury, horror themes, and death are part of the source setting; no sexual content is required by the bot).  
**Visibility:** Private  
**Remixing:** OFF  
**Show full definition:** OFF  
**Show Lorebook entries publicly:** OFF

**Tags — add these eleven selectable tags in this order; RPG and Game occupy the final two positions. Leave the remaining non-reserved slot unused:**
```text
action
adventure
comedy
drama
mystery
scenario
slice-of-life
school
anime
RPG
Game
```

### Look and typography

- **Name font** (`style_title`): Serif
- **Name colour** (`style_title_color`): `#FFF8FF`
- **Accent** (`style_accent`): `#B99AEF`
- **Accent 2** (`style_accent2`): `#83D8D2`
- **Creator's Notes font:** Georgia, serif (already specified by imported HTML in `creator_notes`)
- **Creator's Notes presentation:** preserve the dark violet/black/teal HTML tactical dossier and its inline styling.
- **Avatar/frame:** leave the picture empty until an approved image is selected separately.

### Lorebook

**Attach exactly two Lorebooks:**
1. `JJK RPG System Lorebook` — 165 entries
2. `JJK Universal Lorebook` — 117 entries

**Lorebook summary** (`char_book_summary`; maximum 600 characters)
```text
Combined RPG deployment reference with 282 entries across two complementary books: the 165-entry JJK RPG System Lorebook governs character creation, progression, Stats, Cursed Energy, technique ownership, combat, Domains, Binding Vows, RCT, resources, injuries, recovery, equipment, missions, and campaign state; the 117-entry JJK Universal Lorebook supplies factual setting, people, institutions, techniques, locations, chronology, and character knowledge. Both books must be attached; the Universal book does not grant technique ownership.
```

This summary is a Studio field only and is deliberately absent from the import JSON. Keep **Show Lorebook entries publicly** OFF. The System and Universal books have different roles and both must be attached.

### Trackers and Character Sheet

Use the same tracker configuration as the existing RPG bots:

- Character Sheet (`tracker_sheet`) — **ON**
- Bonds (`tracker_bonds`) — **ON**
- Scene/World (`tracker_world`) — **ON**
- People/Cast (`tracker_cast`) — **ON**
- Choices (`tracker_choices`) — **ON**

Keep **Extra Sheet Entries**, **Custom Blocks**, and **Starting Values** completely empty. The RPG card and attached System Lorebook define and maintain the canonical JJK character state; the default Character Sheet tracker is enabled without adding custom fields.

### Extras

**Recommended models**:
1. GLM 5.3 (Zhipu) — `fta/zai/glm-5.3`
2. Kimi K3 / K3 (Moonshot) — `fta/kimi/k3`

**Theme song** (`char_song`; SoundCloud only)
```text
https://m.soundcloud.com/dlo-snipe/jujutsu-kaisen-op-1-lo-fi-kaikai-kitan-evedlosnipe
```
Title: Jujutsu Kaisen OP 1 Lo-Fi — Kaikai Kitan (Eve)  
Uploader: DLoSnipe.

---

## Reader-supplied API keys — REQUIRED ON

**Allow readers to use their own API key: ON.** This is a Studio/account or reader-side permission, not a Character Card V2 field. It is intentionally absent from both import JSONs. Enable the actual reader-own-key option in the platform and verify it with a test account. Never put an API key or secret in any file. Do not claim this was enabled by importing a card.

## Bot image policy

The card image/avatar is intentionally empty in both JSON files. Select an avatar separately after checking its source and usage permissions. Do not substitute AI-generated artwork or reuse an unapproved wallpaper as an avatar.

## Import and Studio verification checklist

After importing each JSON, open Studio and verify the visible controls:

- [ ] `data.tags` is absent from both import JSONs; add the tag selections manually from this sheet.
- [ ] `data.character_book.description` is absent; paste the correct summary into `char_book_summary`.
- [ ] `data.extensions.goonpai` is absent; no Studio-only setting depends on it.
- [ ] Paste the correct tagline into `char_tagline`.
- [ ] Add the listed tags in the specified order; leave the noted unused slots empty.
- [ ] Name font is Serif; name colour and both accents match the palette.
- [ ] Creator's Notes retain the complete Georgia/serif HTML styling.
- [ ] The SoundCloud track appears as the selected song.
- [ ] Recommended models appear as intended selectable recommendations.
- [ ] Lorebook summary is populated and within 600 characters.
- [ ] Story: attach only JJK Universal Lorebook; RPG: attach JJK RPG System Lorebook and JJK Universal Lorebook.
- [ ] Public Lorebook entries remain OFF.
- [ ] Story: Character Sheet OFF, other four trackers ON. RPG: all five trackers ON. Both: Extra Sheet Entries, Custom Blocks, and Starting Values empty.
- [ ] Reader-supplied API-key access is ON and tested separately.
- [ ] Avatar is still empty.
- [ ] All nine greetings end with a narrative/player-facing invitation outside spoken dialogue; AG9 remains a genuinely blank-slate start.

A JSON parse or static QA pass does not prove any Studio control was applied. Only a live Studio inspection can verify the settings.
