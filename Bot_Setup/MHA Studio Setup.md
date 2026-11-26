# My Hero Academia — GoonPAI Studio Setup and Copy Pack

This is the **manual Studio copy pack** for both MHA bots. The Character Card V2 import JSONs intentionally exclude the public tagline, bot-level tags, Lorebook summary, and all GoonPAI-specific Studio metadata. They do **not** contain `data.tags`, `data.character_book.description`, or `data.extensions.goonpai`. Do not add those values back into the import JSONs. After importing, enter the values below directly in GoonPAI Studio.

The standard `creator_notes` field still contains the styled HTML dossier. That HTML controls the Creator's Notes presentation only; it does not set the separate Studio Look controls. Keep the avatar/image field empty until you choose an image separately.

## Franchise-wide Chat Theme

Both MHA bots share one theme; do not create separate Story and RPG variants. The stylesheet is `Bots/My Hero Academia/Chat Theme/MHA.Chat Theme.css`. It is a standalone GoonPAI-sanitizer-compliant CSS theme with dark and light palettes. The optional image candidates and their source/rights notes are recorded in `Bots/My Hero Academia/Chat Theme/MHA.Chat Theme Background Sources.md`; no image files are packaged in this release because the source rights/download files could not be verified for redistribution. The CSS does not reference images with `url()`.

## My Hero Academia — Story

### Basics

**Name**
```text
My Hero Academia — Story
```

**Tagline** (`char_tagline`; maximum 200 characters)
```text
Open-ended, character-driven My Hero Academia Story Mode. Choose your place in hero society and let the world respond.
```

**Rating:** Safe / general-audience  
**Visibility:** Private  
**Remixing:** OFF  
**Show full definition:** OFF  
**Show Lorebook entries publicly:** OFF

**Tags — add these ten selectable tags in this order; leave the two RPG-reserved slots unused:**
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
```

### Look and typography

- **Name font** (`style_title`): Serif
- **Name colour** (`style_title_color`): `#F2E9DF`
- **Accent** (`style_accent`): `#C28B63`
- **Accent 2** (`style_accent2`): `#1E3554`
- **Creator's Notes font:** Georgia, serif (already specified by the imported HTML in `creator_notes`)
- **Creator's Notes presentation:** preserve the existing navy/blue/ivory/copper gradient dossier, Georgia typography, borders and spacing; do not replace it with plain text.
- **Avatar/frame:** leave the picture empty; do not substitute AI-generated artwork.

### Lorebook

**Lorebook summary** (`char_book_summary`; maximum 600 characters)
```text
Factual My Hero Academia setting reference with 258 entries, covering manga continuity through the extended Chapter 431 epilogue, Quirk society, hero education and licensing, U.A. and other schools, professional hero agencies, police and emergency services, villains and criminal organisations, named characters and families, locations, historical events, and the post-war reconstruction period. Vigilantes material is separately identified as optional prequel continuity.
```

This summary is a Studio field only. It is deliberately absent from the import JSON. Keep **Show Lorebook entries publicly** OFF; the summary and the actual entry contents have separate visibility controls.

### Trackers and Character Sheet

Use the same tracker configuration as the existing Harry Potter Story bots:

- Character Sheet (`tracker_sheet`) — **OFF**
- Bonds (`tracker_bonds`) — **ON**
- Scene/World (`tracker_world`) — **ON**
- People/Cast (`tracker_cast`) — **ON**
- Choices (`tracker_choices`) — **ON**

Keep **Extra Sheet Entries**, **Custom Blocks**, and **Starting Values** completely empty. Do not create descriptive Character Sheet fields for Story. This bot uses the four established Story trackers only; its narrative instructions and character context do not require a Character Sheet tracker.

### Extras

**Recommended models** (use the exact selectable model names/IDs):
1. Kimi K3 / K3 (Moonshot) — `fta/kimi/k3`
2. GLM 5.3 (Zhipu) — `fta/zai/glm-5.3`

**Theme song** (`char_song`; SoundCloud only)
```text
https://m.soundcloud.com/yukihayashiofficial/quintuble?in=yukihayashiofficial%2Fsets%2Fmy-hero-academia-season-7-1
```
Title: Quintuble — Artist: Yuki Hayashi.

---

## My Hero Academia — RPG

### Basics

**Name**
```text
My Hero Academia — RPG
```

**Tagline** (`char_tagline`; maximum 200 characters)
```text
An always-on My Hero Academia RPG. Train your Quirk, master your skills, and shape hero society through play.
```

**Rating:** Safe / general-audience  
**Visibility:** Private  
**Remixing:** OFF  
**Show full definition:** OFF  
**Show Lorebook entries publicly:** OFF

**Tags — add all twelve selectable tags in this order; RPG and Game must occupy the final two positions:**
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

### Look and typography

- **Name font** (`style_title`): Serif
- **Name colour** (`style_title_color`): `#FFF4E8`
- **Accent** (`style_accent`): `#C27B5D`
- **Accent 2** (`style_accent2`): `#4F9DCE`
- **Creator's Notes font:** Georgia, serif (already specified by the imported HTML in `creator_notes`)
- **Creator's Notes presentation:** preserve the existing dark navy/steel-blue/ivory/copper tactical-dossier design and its inline HTML styling.
- **Avatar/frame:** leave the picture empty; do not substitute AI-generated artwork.

### Lorebook

**Lorebook summary** (`char_book_summary`; maximum 600 characters)
```text
Combined RPG deployment reference with 423 entries across two complementary books: the 165-entry MHA RPG System Lorebook governs character creation, attributes, Quirk techniques, training, progression, combat, injury, recovery, equipment, inventory, resources, quests, relationships, and campaign-state procedures; the 258-entry MHA Universal Lorebook supplies factual setting, character, faction, institution, location, and chronology information. The two books serve different purposes and must both be attached.
```

This summary is a Studio field only and is deliberately absent from the import JSON. Keep **Show Lorebook entries publicly** OFF. Attach both the MHA RPG System Lorebook and the MHA Universal Lorebook; do not expose their entries or trigger keys publicly.

### Trackers and Character Sheet

Use the same tracker configuration as the existing Harry Potter RPG bot:

- Character Sheet (`tracker_sheet`) — **ON**
- Bonds (`tracker_bonds`) — **ON**
- Scene/World (`tracker_world`) — **ON**
- People/Cast (`tracker_cast`) — **ON**
- Choices (`tracker_choices`) — **ON**

Keep **Extra Sheet Entries**, **Custom Blocks**, and **Starting Values** completely empty. Do not add a custom list of Character Sheet fields. The MHA RPG prompt and attached System Lorebook define and maintain the canonical setting-specific character state; the existing default Character Sheet tracker is enabled without custom entries.

### Extras

**Recommended models**:
1. GLM 5.3 (Zhipu) — `fta/zai/glm-5.3`
2. Kimi K3 / K3 (Moonshot) — `fta/kimi/k3`

**Theme song** (`char_song`; SoundCloud only)
```text
https://m.soundcloud.com/raijin-senkei/16-hero-a
```
Title: 16. HERO A — Composer: Yuki Hayashi; SoundCloud uploader: Raijin Senkei.

---

## Reader-supplied API keys — REQUIRED ON

**Allow readers to use their own API key: ON.** This is the user's standing requirement for future bots. It is a Studio/account or reader-side permission, not a Character Card V2 field. It is intentionally absent from both import JSONs. Check the live account/platform settings or reader-side key controls, enable the reader's own-key option where the real control exists, and verify with a test account. Never put an API key or secret in any file. Do not claim this was enabled by importing a card.

## Bot image policy

The card image/avatar is intentionally empty in both JSON files. Select any avatar separately after checking its source and usage permissions. The shared franchise chat theme is stored separately under `Bots/My Hero Academia/Chat Theme/`; it is not a bot avatar.

## Import and Studio verification checklist

After importing each JSON, open Studio and verify the actual visible controls:

- [ ] `data.tags` is absent from the import JSON; add the tag selections manually from this sheet.
- [ ] `data.character_book.description` is absent; paste the summary into `char_book_summary`.
- [ ] `data.extensions.goonpai` is absent; no Studio-only setting depends on it.
- [ ] Paste the correct tagline into `char_tagline`.
- [ ] Add the correct tags in the specified order and count.
- [ ] Name font is Serif; name colour and both accents match the palette.
- [ ] Creator's Notes retain the complete Georgia/serif HTML styling.
- [ ] Theme song appears as the chosen SoundCloud track.
- [ ] Recommended models appear as the intended selectable recommendations.
- [ ] Lorebook summary is populated and within 600 characters.
- [ ] Public Lorebook entries remain OFF.
- [ ] Story: Character Sheet OFF and Bonds/Scene/World/People/Cast/Choices ON. RPG: all five trackers ON. Both: Extra Sheet Entries, Custom Blocks and Starting Values empty.
- [ ] Reader-supplied API-key access is ON and tested separately.
- [ ] Avatar is still empty.
- [ ] All nine greetings end in narration / an out-of-dialogue player invitation, never a final spoken character line; AG9 remains genuinely custom.

A JSON parse or static QA pass does not prove any Studio control was applied. Only a live Studio inspection can verify the settings.
