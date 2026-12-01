# Where Winds Meet — RPG — GoonPAI Studio Setup and Copy Pack

**Purpose:** manual Studio/account setup for this specific Character Card V2 bot. These are intended settings, not proof that the live platform has applied them.

## Basic identity

**Name**

```text
Where Winds Meet — RPG
```

**Public tagline** (`char_tagline`; maximum 200 characters)

```text
An always-on wuxia RPG. Walk the jianghu, master your martial path, uncover secrets, and choose what kind of legend you become.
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

Add only actual selectable tags. The final two available slots are reserved for RPG bots and must be `RPG` and `Game`.

```text
slice-of-life
mystery
drama
fantasy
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
#F0E8D7
```

**Accent** (`style_accent`)

```text
#42695C
```

**Accent 2** (`style_accent2`)

```text
#C5A15C
```

**Franchise chat stylesheet**

`Bots/Where Winds Meet/Chat Theme/WWM.Chat Theme.css` is the single shared WWM stylesheet. It follows the dark ink, muted jade and aged-gold palette and supplies both dark and light modes. It is separate from the Studio Look values and is never embedded in the Character Card or Lorebooks. No background image is packaged; the official key-art reference below remains a manual selection source only.

**Creator's Notes typography and presentation**

- Font: Georgia, serif.
- Preserve the full styled HTML in the imported card's `creator_notes` field.
- Visual direction: dark ink, muted jade, aged gold and warm paper; avoid neon or modern UI styling.

## Lorebook summary and attachments

**Lorebook summary** (`char_book_summary`; maximum 600 characters)

```text
Combined 435-entry deployment: the 226-entry WWM RPG System governs player agency, martial arts, combat, Mystic Skills, Inner Ways, resources, gear, Gear Attuning, progression, quests and campaign state. The 209-entry WWM Universal Lorebook supplies factual jianghu setting, people, factions, regions and chronology.
```

**Required source attachments**

- `Bots/Where Winds Meet/Deployment Lorebooks/WWM.RPG System Lorebook.json` — 226 entries — mechanics and campaign-state rules.
- `Bots/Where Winds Meet/Deployment Lorebooks/WWM.Universal Lorebook.json` — 209 entries — factual setting, people, factions, regions, history and chronology.

**Attachment rule**

Attach both source Lorebooks separately. The Character Card V2 `character_book` contains a merged 435-entry portability snapshot; do not attach that embedded snapshot in addition to the two separate source books. Never attach a different franchise's RPG System Lorebook.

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
Leave completely empty. Initialize from the active WWM bot prompt, attached System Lorebook and the player's established campaign state.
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

These are runtime recommendations, not authoring tools and not a claim of runtime testing.

## Theme song

**Theme song** (`char_song`; SoundCloud only)

```text

```

No SoundCloud upload of the official Where Winds Meet soundtrack could be verified during this review. Keep this field unassigned until a real SoundCloud track is confirmed. Do not substitute Spotify, Apple Music, YouTube or a fabricated SoundCloud URL. The official soundtrack is documented on the [Where Winds Meet official website](https://www.wherewindsmeetgame.com/), but that is not a SoundCloud track.

## Avatar and image source

**Recommended official key art:** [Where Winds Meet — Epic Games Store](https://store.epicgames.com/en-US/p/where-winds-meet-58a176?lang=en-US)

**Direct image reference:** https://cdn1.epicgames.com/spt-assets/a55e4c8b015d445195aab2f028deace6/where-winds-meet-goctg.jpg

Use the official store key art as the avatar reference if selecting artwork manually. The Character Card V2 export leaves the avatar/image field unset; the image must be selected in Studio. Do not replace official art with generated artwork.

## Reader-supplied API-key permission

**Allow readers to use their own API key: ON.** This is a Studio/account or reader-side permission, not a Character Card V2 field. Never store API keys or secrets in the card or repository. Static files cannot prove that the live permission is enabled.

## Character Card V2 / Studio separation

The import JSON omits all Studio-only payloads:

- `data.tags`
- `data.character_book.description`
- the entire `data.extensions.goonpai` object

Enter the tagline, public tags, Lorebook summary, Look values, trackers, rating, visibility, privacy controls, model recommendations, SoundCloud theme-song selection and reader API-key permission manually from this sheet.

Preserve the standard V2 data fields, all 435 portability-snapshot Lorebook entries and their content/keys/metadata, the styled `creator_notes` HTML and the standard `depth_prompt` extension.

## Manual Studio entry checklist (not release QA)

- [ ] Name and tagline entered.
- [ ] Rating Safe and Private visibility selected.
- [ ] Remixing, full-definition display and public Lorebook visibility are OFF.
- [ ] Bot-level tags added in the exact order above, with `RPG` and `Game` last.
- [ ] Look controls match the jade/ink/gold palette.
- [ ] Creator's Notes preserve the Georgia/serif HTML.
- [ ] Lorebook summary pasted and within 600 characters.
- [ ] Both source Lorebooks attached separately; no duplicate merged card copy.
- [ ] Character Sheet and all four other trackers are ON.
- [ ] Extra Sheet Entries, Custom Blocks and Starting Values remain empty.
- [ ] GLM 5.3 and Kimi K3 set as runtime recommendations.
- [ ] Theme song remains blank until a verified SoundCloud track is available.
- [ ] Official avatar artwork is selected manually from the source above, if approved.
- [ ] Reader-supplied API-key permission is intended ON.

Static package QA does not include live GoonPAI imports, Studio configuration checks, reader/test-account checks, account permission tests or runtime model playtests. Never claim that a Studio-only setting has been applied or verified from this file alone.
