# Marvel — Story — GoonPAI Studio Setup and Copy Pack

**Purpose:** manual Studio/account setup for this Character Card V2 bot. Values below are intended settings, not proof that the live platform has applied them.

## Basic identity

**Name**
```text
Marvel — Story
```

**Public tagline** (`char_tagline`; maximum 200 characters)
```text
Explore the Marvel universe through an open-ended story shaped by your character, your choices and the continuity you choose.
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

Add these actual selectable tags in this exact order. Story bots leave the final two RPG-only slots unused.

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
#D74752
```

**Accent 2** (`style_accent2`)
```text
#8FBAD6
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
Factual 77-entry Marvel Comics reference: Earth-616 default, alternate Earths, campaign eras, knowledge boundaries, distinct power origins, major heroes and teams, factions, institutions, locations, technology, mysticism and cosmic history. Lorebook entries are narrator reference only; campaign continuity and player identity remain user-selected.
```

Character summary length: 348 / 600 characters.

### Source architecture

- `Bots/Marvel/Deployment Lorebooks/MAR.Universal Lorebook.json` — 77 entries — factual Marvel continuity, characters, groups, locations, power origins and chronology.

**Attachment rule**

Attach only MAR.Universal Lorebook. Do not attach MAR.RPG System Lorebook to Story. The card's embedded V2 book is a portability snapshot; when the source Lorebook is attached separately, do not load both copies.

## Trackers and Character Sheet

**Character Sheet (`tracker_sheet`):** OFF  
**Bonds (`tracker_bonds`):** ON  
**Scene / World (`tracker_world`):** ON  
**People / Cast (`tracker_cast`):** ON  
**Choices (`tracker_choices`):** ON

**Extra Sheet Entries:** leave completely empty.  
**Custom Blocks:** leave completely empty.  
**Starting Values:** leave completely empty.

## Runtime model recommendations

**Recommended Model 1**
```text
Kimi K3 / K3 (Moonshot)
fta/kimi/k3
```

**Recommended Model 2**
```text
GLM 5.3 (Zhipu)
fta/zai/glm-5.3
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
- [ ] Only the factual Universal Lorebook is attached; no duplicate embedded copy.
- [ ] Character Sheet and other trackers match the values above.
- [ ] Extra Sheet Entries, Custom Blocks and Starting Values remain empty.
- [ ] Recommended models selected.
- [ ] Theme song remains blank until an appropriate SoundCloud source is verified.
- [ ] Reader-supplied API-key permission is intended ON.
- [ ] Avatar remains empty until approved artwork is chosen.

Static package QA does not include live GoonPAI imports, Studio configuration checks, reader/test-account checks, account permission tests or runtime model playtests. Never claim that a Studio-only setting has been applied or verified from this file alone.
