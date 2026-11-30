# Genshin Impact — RPG — GoonPAI Studio Setup and Copy Pack

**Purpose:** manual Studio/account configuration for this one bot. The Character Card V2 JSON contains the bot content and embedded Lorebook entries; it does not establish Studio-only settings. Apply these values in Studio separately. This pack records intended values; it does not claim that a live Studio setting has been applied.

## Basic identity

**Name**
```text
Genshin Impact — RPG
```

**Public tagline** (`char_tagline`, maximum 200 characters)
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

Enter the actual selectable tags in this exact order. The final two available tag slots are reserved for RPG bots; Story bots leave those reserved slots empty. These selections are Studio-only and are not Lorebook entry tags.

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

**Creator’s Notes presentation**
Preserve the complete styled HTML already stored in the imported card’s `creator_notes` field. The dossier uses Georgia/serif typography and its franchise-specific colour treatment. Do not flatten, shorten, or replace it. The imported Creator’s Notes styling does not set the Studio Look controls; configure those separately below.

## Lorebook summary and attachments

**Lorebook summary** (`char_book_summary`; maximum 600 characters)
```text
Combined 435-entry deployment: the Genshin RPG System Lorebook (176 entries) governs character creation, stats, progression, elemental mechanics, combat, equipment, recovery, quests, NPCs and campaign state. The Genshin Universal Lorebook (259 entries) supplies factual Teyvat setting, characters, factions, locations and chronology. The Universal book does not grant ability ownership.
```

**Recommended branched/source loadout for Genshin Impact — RPG:**

- `GI.RPG System Lorebook.json` — 176 entries — Executable RPG mechanics and canonical character state.
- `GI.Universal Lorebook.json` — 259 entries — Factual Teyvat setting and character reference.

Attach exactly the listed source books. The System Lorebook is included only for RPG bots; the Universal Lorebook remains factual setting reference.


No alternate merged architecture is defined; use the exact files listed above.

The V2 card may contain a merged `character_book` snapshot for portability. Do not attach duplicate copies of identical entries on top of that same embedded content. When using separate Studio Lorebooks, use the chosen set above and avoid loading the merged card copy a second time. HP branched and standalone architectures are alternatives, not additive attachments.

## Trackers and Character Sheet

**Character Sheet** (`tracker_sheet`)
```text
ON
```

**Bonds** (`tracker_bonds`)
```text
ON
```

**Scene / World** (`tracker_world`)
```text
ON
```

**People / Cast** (`tracker_cast`)
```text
ON
```

**Choices** (`tracker_choices`)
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
Leave completely empty; initialise from the bot’s authoritative prompt, attached System Lorebook (RPG only), and the player’s established persona/campaign state.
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

## Theme song

**Theme song** (`char_song`; SoundCloud only)
```text
https://m.soundcloud.com/phirito/genshin-impact-original-soundtrack-combatdomain-theme-13-liyue-battle-theme-ii
```

**Track:** Genshin Impact OST: Combat - Domain Theme 13 - Liyue Battle Theme II  
**Artist / uploader:** Phirito upload; Genshin Impact soundtrack.

The URL is selected as the SoundCloud theme-song candidate for this bot. SoundCloud can change upload availability or playback permissions; the link itself is the chosen track reference.

## Reader-supplied API-key permission

**Allow readers to use their own API key:** ON. This is a Studio/account-level permission, not a Character Card V2 field. Do not store API keys or secrets in the card, copy pack, or repository. A static project file records intended configuration only and cannot prove that the account permission is currently applied.

## Image and avatar policy

Keep the imported card avatar/image field empty until a specific approved source image is selected and checked for usage/redistribution suitability. Do not substitute AI-generated artwork unless the user explicitly requests it. A chat-theme background, if any, is separate from the bot avatar.

## Character Card V2 / Studio separation

The corresponding import JSON must omit all three Studio-only payloads: `data.tags`, `data.character_book.description`, and the entire `data.extensions.goonpai` object. The public tagline, selected bot-level tags, Lorebook summary, Look values, trackers, recommended models, Theme song, privacy controls, and reader API-key permission are entered manually from this file. Keep the actual `character_book.entries` and their trigger keys/tags intact; those are bot content, not Studio tag selections. The `creator_notes` field is ordinary card content and remains populated with its styled HTML.

## Manual Studio entry checklist (not release QA)

- [ ] Name and tagline entered.
- [ ] Rating and Private visibility selected.
- [ ] Remixing, full-definition display and public Lorebook entries are OFF.
- [ ] Bot-level tags added in the specified order.
- [ ] Look controls match the listed values.
- [ ] Creator’s Notes retain their existing styled HTML/Georgia presentation.
- [ ] Lorebook summary pasted and within 600 characters.
- [ ] Correct Lorebook architecture/loadout selected; no duplicate copies attached.
- [ ] Tracker switches match the listed settings; extra fields/blocks/starting values remain empty.
- [ ] Recommended models and SoundCloud theme song selected.
- [ ] Reader-supplied API-key permission is intended ON.
- [ ] Avatar remains empty until separately approved artwork is chosen.

Static project QA does not include live Studio imports, live permission checks, reader/test-account checks, or runtime model tests. Do not describe these manual settings as applied or verified unless separately confirmed by the user.
