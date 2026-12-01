# RPG / GoonPAI Catalogue — Current Repository Handoff

**Last synced:** 1 December 2026  
**Main source repository:** `Hollow-Equinox/RP-Bots-Full-Catalogue`  
**Dedicated WWM repository:** `Hollow-Equinox/Where-Winds-Meet-GoonPAI-lorebook`  
**Chat-theme repository:** `Hollow-Equinox/Echo-s-GoonPAI-Chat-Themes`  
**Private reference repository:** `Hollow-Equinox/Extra-Files-Dump-Repo`

This handoff reflects the active GitHub source files after the 1 December 2026 source-level sync. The main repository and `Project Manifest.json` are the catalogue source of truth. Re-read the live repository trees before continuing; do not rely on old local paths, archives, or stale import bundles.

All thirteen independent bot-specific GoonPAI Studio setup packs are complete, committed and registered; do not rebuild them. The current catalogue includes 13 Character Card V2 exports (six Story and seven RPG), seven standalone RPG Creator’s Notes HTML sources, and six private player-side starting profiles. The 1 December follow-through corrected non-hybrid HP 1991 isolation wording, reconciled the Dandy source-only counts, synchronized the WWM private user-sided master to its dedicated mirror, completed the five franchise themes and removed background-image binaries whose redistribution rights were not established. All seven Creator’s Notes HTML sources exactly match their embedded RPG card fields. No live GoonPAI import, Studio configuration check or runtime playtest has been performed.


## 1 December 2026 source-level follow-through

- Harry Potter 1991 isolation: the 160-entry 1991-only RPG System, the 629-entry 1991 RPG card portability snapshot, the 473-entry 1991 standalone factual master, both 1991 behavior prompts, and both 1991 Studio packs contain no Ancient Magic, Ancient Mana, Hogwarts Legacy or Hybrid Timeline references. The 1991 System and embedded card use period-neutral spell/campaign wording. The 1890 and Hybrid sources retain their intended special-system material.
- Dandy's World: source-only Lorebooks contain 157 factual Story entries and 146 RPG System entries. The latest documented patch remains 1.0.8 (25 November 2026; details TBA). A new Roblox build was observed on 1 December at 01:58 UTC, but no public patch notes or verified version label were available; no mechanics were inferred. No Dandy card or Studio pack is deployed.
- WWM mirror: all four prompt/Lorebook source files match exactly between the main catalogue and dedicated WWM repository. The 49,223-character user-sided master includes the private one-time Player Character start; that profile must never be copied into bot-facing or world-facing files.
- Shared franchise themes: five themes are present (Genshin, Harry Potter, JJK, MHA and WWM), each with dark/light palettes. All thirteen deployed bot setup packs point to the correct franchise stylesheet. No background image binaries are packaged; source-only art candidates remain in the manifest until redistribution rights are clear.
- Creator's Notes parity: all seven standalone RPG HTML sources match their corresponding card creator_notes fields exactly.
- Inventory: the master manifest records 95 current source files and its SHA-256 sidecar is kept in sync. No ZIP archive is registered in the main repository.



## Repository layout and status

### Main catalogue

`Hollow-Equinox/RP-Bots-Full-Catalogue` contains the active RPG Character Card V2 exports, deployment lorebooks, bot-facing behaviour prompts, private user-sided master prompts, chat themes/assets, Creator's Notes HTML, project documentation, manifest and static QA tools.

The seven current RPG card export totals are recorded in `Project Manifest.json` under `main_repository_character_card_entry_counts`:

| RPG card | Current embedded Lorebook entries |
|---|---:|
| Genshin Impact — RPG | 423 |
| Harry Potter 1991 — RPG | 629 |
| Hogwarts Legacy 1890 — RPG | 789 |
| Harry Potter Hybrid 1991 — RPG | 885 |
| Jujutsu Kaisen — RPG | 352 |
| My Hero Academia — RPG | 484 |
| Where Winds Meet — RPG | 435 |

These current card totals are not interchangeable with totals from older audited-import ZIPs. Do not replace the six current GitHub card exports with a dated ZIP snapshot.

The seven RPG Creator's Notes are expanded, styled HTML dossiers. The seven standalone HTML source copies are under `Bot Setup/Creator Notes/`, alongside `Creator_Notes_QA.json`. Their private player-only starting grants are not embedded in Creator's Notes or deployed NPC/canon-character fields.

### Current lorebook architecture and entry counts

| Setting | RPG System | Universal / factual reference | Additional timeline sources |
|---|---:|---:|---|
| Genshin Impact | 164 | 259 | None; the Universal book is shared by Story and RPG |
| Jujutsu Kaisen | 165 | 187 | Modulo remains a separate 2086 continuity branch |
| My Hero Academia | 165 | 319 | One integrated Universal reference; Story does not receive the RPG System |
| Harry Potter | 185 shared mechanics entries; 160-entry 1991-safe RPG variant | 399 | 1991 timeline: 73; 1890 timeline: 206; Hybrid bridge: 23 |
| Where Winds Meet | 226 | 209 | Use WWM-native progression; do not add generic Total Level 20 mechanics |

Harry Potter standalone factual masters contain 473 entries for 1991, 606 for 1890 and 680 for Hybrid. The non-hybrid 1991 RPG card contains its 160-entry campaign-safe mechanics variant and has zero Ancient Magic, Ancient Mana, Hogwarts Legacy or Hybrid Timeline references. The 1991 standalone factual master and both 1991 Studio setup packs follow the same no-cross-era naming boundary. The 1890 and Hybrid campaigns establish Ancient Magic; the presence of an index does not itself grant a character attunement or ownership. Personal opt-out and global-off rules remain separate.

Story bots receive factual setting references only. RPG System Lorebooks and RPG behaviour prompts attach only to their respective RPG bots. Reference presence never grants ownership of a Quirk, technique, Vision, spell, weapon, relationship or other character-specific ability.

### Private user-sided master prompts

The current player-side text sources are kept separate from deployed bot prompts:

- `Bots/Generic/Behavior Prompts/Ge.User-Sided RPG Master Behavior Prompt.txt`
- `Bots/Genshin Impact/Behavior Prompts/GI.User-Sided RPG Master Behavior Prompt.txt`
- `Bots/Harry Potter/Behavior Prompts/HP.User-Sided RPG Master Behavior Prompt.txt`
- `Bots/Jujutsu Kaisen/Behavior Prompts/JJK.User-Sided RPG Master Behavior Prompt.txt`
- `Bots/My Hero Academia/Behavior Prompts/MHA.User-Sided RPG Master Behavior Prompt.txt`
- `Bots/Where Winds Meet/Behavior Prompts/WWM.User-Sided RPG Master Behavior Prompt.txt`

These contain the player's own starting profiles and personal procedures. They must not be copied into deployed System Prompts, Character Cards, Creator's Notes, deployment Lorebooks, NPCs or canon characters. The WWM prompt uses WWM-native progression and its own player-only start.

The main catalogue also includes the compact WWM bot-sided deployment prompt at `Bots/Where Winds Meet/Behavior Prompts/WWM.RPG Bot Behavior Prompt.txt`.

### WWM RPG Character Card V2 deployment

`Bots/Where Winds Meet/Full bot .json exports/Where Winds Meet — RPG.json` is the active WWM RPG Character Card V2 export. It contains a 435-entry portability snapshot built from the 209-entry Universal Lorebook and 226-entry RPG System Lorebook. Each entry is retained by exact source name and content, and card-local entry IDs are unique. The two source Lorebooks remain separate Studio attachments; do not attach the merged 435-entry card snapshot as a third duplicate Lorebook. The card has nine alternate greetings, a 14,087-character System Prompt, and its styled Creator's Notes are mirrored at `Bot Setup/Creator Notes/Where Winds Meet RPG.html`. The thirteenth Studio copy pack is `Bot Setup/Where_Winds_Meet_-_RPG Studio Setup.md`. Its SoundCloud theme-song field remains blank until a real SoundCloud upload is verified.

### WWM repository synchronization

The four current WWM source files are maintained in both repositories and have matching Git blob content:

- `Behavior Prompts/WWM.RPG Bot Behavior Prompt.txt`
- `Behavior Prompts/WWM.User-Sided RPG Master Behavior Prompt.txt`
- `Deployment Lorebooks/WWM.RPG System Lorebook.json` — **226 entries**
- `Deployment Lorebooks/WWM.Universal Lorebook.json` — **209 entries**

In the main catalogue, these files are under `Bots/Where Winds Meet/`. The dedicated WWM README records the corrected 226/209 counts and private user-side profile boundary. The 49,223-character user-sided master was synchronized to the main catalogue on 1 December; all four files now match by exact Git blob SHA. Older 229-entry System Lorebook copies and older prompt text are superseded. Internal "Model 1" labels were removed from the active WWM prompt text and filenames remain version-neutral.

Keep the RPG System Lorebook and factual Universal Lorebook separate. Keep the user-sided master separate from the bot-sided prompt.

### Chat themes and private reference material

- `Hollow-Equinox/Echo-s-GoonPAI-Chat-Themes` is the dedicated theme repository for five shared CSS themes: Genshin Impact, Harry Potter, Jujutsu Kaisen, My Hero Academia and Where Winds Meet. The five CSS files match the main catalogue by exact Git blob SHA. No background image binaries are packaged; unverified MHA/JJK image binaries were removed from both public repositories on 1 December, with source references and credits retained in the main manifest.
- Keep `Hollow-Equinox/Extra-Files-Dump-Repo` private. Its Lyozes saved-page reference, page assets and reference image are unique source/reference material for the Creator's Notes design. Do not make this repository public.

## Project documentation and QA

The current text companions for the GoonPAI bot-creation instructions, RPG file-creation instructions, private source/dependency mapping and release notes are under `Bot Setup/` as `.docx.txt` files. Use those text companions as the current text source when they differ from the older binary `.docx` copies. The release-notes text begins with the 1 December 2026 source-level corrections and audit follow-through.

Static QA tools are under `QA Tools/`:

- `README.md`
- `Static_QA.json`
- `run release qa.py`

The QA script checks static package integrity, JSON parsing, Lorebook structure, prompt limits, manifest entries and setting-specific consistency. It does not prove that a live GoonPAI import, Studio control, account permission or runtime model interaction works.

The external-API user custom-prompt field has a user-reported storage limit of 120,000 characters. The 28,000-character effective reading window applies to GoonPAI bot-side deployment prompts only; do not carry that figure over to user-side context. The six catalogue user-sided master prompt files are full source/reference masters, not automatically paste-ready: the Generic, Genshin Impact, Harry Potter, Jujutsu Kaisen and My Hero Academia files exceed 120,000 characters, while the Where Winds Meet file is within the stated storage limit. Keep the full masters intact. Before a master exceeding 120,000 characters is used in the user-side field, create a separate deployment-ready derivative within 120,000 characters and validate it; never truncate the source arbitrarily. The effective reading behaviour of the external-API user-side field has not been independently verified.

## Removed or deliberately excluded material

- The incomplete/dated ZIP archives are not committed to the active repositories. When an archive's constituent files already exist individually, use the individual GitHub sources rather than uploading a redundant ZIP.
- The 29 November Studio Setup Copy Packs ZIP remains excluded because it is a stale, mismatched archive. Its replacement is complete: all thirteen independent, bot-specific Studio setup packs are committed, linked from `Bot Setup/GoonPAI Studio Setup Packs - Index.md`, and registered in `Project Manifest.json`. Do not rebuild or replace these current packs as a routine step. Three older family-level setup sheets were removed; the current bot-specific pack index is active.
- The audited bot-import ZIP and full-catalogue ZIP are redundant/historical relative to the individual source files. Do not use them to overwrite the active repository.
- The older WWM source bundle is superseded by the current four synchronized source files. Do not commit the WWM source bundle ZIP.
- The superseded HP prompt-only index supplement was removed; its reference definitions are consolidated in the shared HP RPG System Lorebook and HP behaviour prompt.
- Temporary renders, screenshot montages, extracted MHTML fragments, superseded drafts and older QA reports are not active source files.
- The private Lyozes reference material remains in the separate private repository.

No ZIP archives are needed in the active source repositories. Do not create a ZIP merely to duplicate a set of files already represented individually.

## Latest card review — 30 November 2026

The deferred RPG card revisions for **Hogwarts Legacy 1890 — RPG** and **Harry Potter Hybrid 1991 — RPG** have now been completed in place. Both embedded System Prompt copies explicitly identify the 185-entry `Harry Potter RPG System Lorebook`; their standalone bot-sided `.txt` prompt sources were synchronized to the corrected main prompt bodies. The card-specific execution addenda remain embedded in their respective cards. The 1890 third alternate greeting was corrected to remove a later-era professor; the Hybrid greetings were checked for 1890/1991 cast leakage, and the separately named healer Miriam Strout was retained. The 789- and 885-entry embedded card Lorebooks were preserved without edits. Both cards retain nine answerable alternate greetings and remain under the 28,000-character effective prompt-reading window.

## Genshin Universal freshness audit — 30 November 2026

Audited the 259-entry `GI.Universal Lorebook.json` against official Genshin Impact publications since its last content commit (`a62acc5053399b1481e0bc1f0a1d0f065f23dd93`, 27 November 2026 at 14:39:44 UTC). No new official in-game setting or story material requiring a Lorebook addition was found after that revision. The 27 November Miliastra Wonderland web event explicitly states that its content does not represent actual in-game story, setting or gameplay features; the same day's Threads post is a social-media giveaway. The 30 November homepage item is December calendar-wallpaper material. These are correctly excluded from the factual setting Lorebook.

The existing book already covers the recent substantive material relevant to the current Version 7.2 snapshot: Chapter VII Acts V and VI, the Snezhnaya additions and encounter content, and the 22 November Zibai and Linnea character-story material (including GI.245–248). The latest official game-version update notice remains Version 7.2, posted 4 November 2026. No Lorebook entries were added or removed, and neither Genshin card needed a derived-copy update. Static structure review found 259 entries, unique entry IDs, and one non-contiguous identifier (`GI.259` absent between GI.258 and GI.260); existing IDs were preserved rather than renumbered.

Official sources checked: [Version 7.2 Update Details](https://genshin.hoyoverse.com/en/news/detail/167187); [Miliastra Wonderland web event, 27 November](https://genshin.hoyoverse.com/en/news/detail/167477); [Official Threads account event, 27 November](https://genshin.hoyoverse.com/en/news/detail/167454); [Zibai character notes, 22 November](https://genshin.hoyoverse.com/en/news/detail/167394); [Linnea character notes, 22 November](https://genshin.hoyoverse.com/en/news/detail/167398); [official news page](https://genshin.hoyoverse.com/en/news/).

## Private player-side starting-profile QA — 30 November 2026

Completed static review of all six user-sided master prompts. Each profile is explicitly private to the human user's Player Character, applies once per campaign, and forbids copying its grants into bot prompts, Character Notes, Creator's Notes, Character Cards or deployment Lorebooks.

- **Generic:** all player-usable Reference Ability and Mastery entries at Total Level 20; Raw / Universal Mana Nature.
- **Genshin:** all player-usable Reference Ability and Mastery entries at Total Level 20; Raw / Universal Nature is kept separate from Visions, Gnoses, Delusions, Dragon Sovereign power and Traveler resonances.
- **Harry Potter:** the eleven Ancient Magic Abilities and five Masteries at Total Level 20 only in Ancient-Magic-enabled 1890 or Hybrid campaigns; pure non-hybrid 1991 remains outside that package.
- **Jujutsu Kaisen:** Cursed Technique and Jujutsu Mastery index package at Total Level 20; no invented elemental Cursed Energy Nature; Limitless/Six Eyes is limited to compatible original-character or alternate-universe premises.
- **My Hero Academia:** Quirk Technique and Physical Mastery index package at Total Level 20; composite-Quirk compatibility is a private Player Character premise; One For All remains distinct from All For One and cannot be assigned over a fixed-canon owner.
- **Where Winds Meet:** added the missing player-only high-power start to the WWM user-sided master. It uses native Character Level and Solo Mode Level separately, plus Martial Arts, Mystic Skills, Inner Ways, gear progression and Gear Attuning/active affixes; no cumulative Total Level 20 track is introduced.

Checked all thirteen current Character Card V2 exports for leakage of the private profile blocks; none was found. This was static source review only, not a live API or GoonPAI runtime test.

## Remaining work and operating boundaries

1. The only manifest-listed source/documentation synchronization item still outstanding is the four older binary DOCX files. Their adjacent `.docx.txt` companions are the current text sources; do not treat the older binaries as current.
2. Dandy's World remains source-only: 157-entry factual Story Lorebook and 146-entry RPG System Lorebook; no Character Card V2 export or Studio setup pack is deployed. Do not infer update mechanics from the unclassified 1 December Roblox build.
3. Preserve the WWM 435-entry portability snapshot and the two separate 226/209 source attachments; do not create duplicates. Keep its private user-sided master out of the bot card and Lorebooks.
4. All five shared franchise themes are complete and mirrored. Do not recreate them or add wallpaper binaries unless redistribution rights are established.
5. Keep live GoonPAI imports, Studio/account checks, permission checks and GLM/Kimi runtime playtests outside routine source QA unless a separate live task is requested.

## Core rules

- Keep prompts self-contained; do not rely on another prompt, hidden index or external document to supply essential behaviour.
- Do not add internal project Model or Revision numbers to active filenames, Lorebook names, entry names, prompt titles, metadata or deployed content.
- Keep user-sided player grants separate from deployed bot behaviour and from NPC/canon characters.
- Keep pure Harry Potter 1991 self-contained. Its behavior prompts, RPG System source, cards, standalone setting master and Studio setup packs contain no Ancient Magic, Ancient Mana, Hogwarts Legacy or Hybrid Timeline references; do not add cross-era or special-system exclusion wording to those configuration sources.
- Preserve setting-specific terminology, ownership rules and progression systems. Do not force a generic high-power framework into settings that use a different progression model.
- Keep the private reference repository private.
