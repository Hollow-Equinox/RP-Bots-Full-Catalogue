# GoonPAI Studio Setup Packs — Catalogue Index

Each deployed Character Card V2 bot has one independent, field-by-field manual Studio setup pack. Use the document that matches the exact bot name and mode.

| Bot | Setup pack |
|---|---|
| Genshin Impact — Story | [Genshin_Impact_-_Story Studio Setup.md](<Genshin_Impact_-_Story Studio Setup.md>) |
| Genshin Impact — RPG | [Genshin_Impact_-_RPG Studio Setup.md](<Genshin_Impact_-_RPG Studio Setup.md>) |
| Harry Potter 1991 — Story | [Harry_Potter_1991_-_Story Studio Setup.md](<Harry_Potter_1991_-_Story Studio Setup.md>) |
| Harry Potter 1991 — RPG | [Harry_Potter_1991_-_RPG Studio Setup.md](<Harry_Potter_1991_-_RPG Studio Setup.md>) |
| Hogwarts Legacy 1890 — Story | [Hogwarts_Legacy_1890_-_Story Studio Setup.md](<Hogwarts_Legacy_1890_-_Story Studio Setup.md>) |
| Hogwarts Legacy 1890 — RPG | [Hogwarts_Legacy_1890_-_RPG Studio Setup.md](<Hogwarts_Legacy_1890_-_RPG Studio Setup.md>) |
| Harry Potter Hybrid 1991 — Story | [Harry_Potter_Hybrid_1991_-_Story Studio Setup.md](<Harry_Potter_Hybrid_1991_-_Story Studio Setup.md>) |
| Harry Potter Hybrid 1991 — RPG | [Harry_Potter_Hybrid_1991_-_RPG Studio Setup.md](<Harry_Potter_Hybrid_1991_-_RPG Studio Setup.md>) |
| Jujutsu Kaisen — Story | [Jujutsu_Kaisen_-_Story Studio Setup.md](<Jujutsu_Kaisen_-_Story Studio Setup.md>) |
| Jujutsu Kaisen — RPG | [Jujutsu_Kaisen_-_RPG Studio Setup.md](<Jujutsu_Kaisen_-_RPG Studio Setup.md>) |
| My Hero Academia — Story | [My_Hero_Academia_-_Story Studio Setup.md](<My_Hero_Academia_-_Story Studio Setup.md>) |
| My Hero Academia — RPG | [My_Hero_Academia_-_RPG Studio Setup.md](<My_Hero_Academia_-_RPG Studio Setup.md>) |
| Where Winds Meet — RPG | [Where_Winds_Meet_-_RPG Studio Setup.md](<Where_Winds_Meet_-_RPG Studio Setup.md>) |
| Marvel — Story | [Marvel_-_Story Studio Setup.md](<Marvel_-_Story Studio Setup.md>) |
| Marvel — RPG | [Marvel_-_RPG Studio Setup.md](<Marvel_-_RPG Studio Setup.md>) |

## Shared configuration rules

- All nineteen bots use Private visibility. Remixing, full-definition display and public Lorebook-entry visibility are OFF.
- Rating is Safe except Jujutsu Kaisen Story/RPG, which use Mature.
- All bots use Serif name typography; Creator's Notes retain their existing Georgia/serif HTML.
- Story bots: Character Sheet OFF; Bonds, Scene/World, People/Cast and Choices ON.
- RPG bots: Character Sheet, Bonds, Scene/World, People/Cast and Choices ON.
- Extra Sheet Entries, Custom Blocks and Starting Values remain empty.
- Reader-supplied API-key access is intended ON. It is a Studio/account or reader-side permission, not an import field.
- RPG bots use the final two tag slots for the exact tags `RPG` and `Game`. Story bots leave those slots empty.
- Bot-level tags, taglines, Studio Lorebook summaries, Look values, models and theme songs belong in Studio setup, not in `data.tags`, `data.character_book.description` or `data.extensions.goonpai` in the V2 import.
- Keep the separate source Lorebooks as the active attachments; do not also load the merged `character_book` portability snapshot as a duplicate.
- Harry Potter 1991 RPG uses its 160-entry period-safe System Lorebook. It must not use the shared 185-entry HP RPG System.
- For the other two HP RPG bots, the full 185-entry System Lorebook applies. Each HP bot chooses either its branched factual loadout or the corresponding standalone factual master, never both.

## Shared franchise chat themes

One CSS theme is shared by every Story and RPG bot within the same franchise. Do not create mode-specific or timeline-specific duplicates. Each stylesheet has dark and light palettes and remains separate from Character Card V2 imports and Lorebook JSON.

| Franchise | Shared stylesheet |
|---|---|
| Genshin Impact | `Bots/Genshin Impact/Chat Theme/GI.Chat Theme.css` |
| Harry Potter (1991, 1890 and Hybrid) | `Bots/Harry Potter/Chat Theme/HP.Chat Theme.css` |
| Jujutsu Kaisen | `Bots/Jujutsu Kaisen/Chat Theme/JJK.Chat Theme.css` |
| My Hero Academia | `Bots/My Hero Academia/Chat Theme/MHA.Chat Theme.css` |
| Where Winds Meet | `Bots/Where Winds Meet/Chat Theme/WWM.Chat Theme.css` |
| Marvel | `Bots/Marvel/Chat Theme/MAR.Chat Theme.css` |

No third-party background-image binaries are currently packaged in the public theme repositories because redistribution permission was not established. Source-only artwork candidates and credits remain in the master Project Manifest; select visual assets manually only when the source and licence permit.

Generic RPG is a system module rather than a deployed franchise bot. Dandy's World remains a source-only setting and has no Character Card V2 bot or franchise CSS theme in the current deployment set.

These are intended manual setup values. Static repository checks do not verify live GoonPAI Studio state, account permissions or runtime model behaviour.


## Dragon Ball

| Bot | Studio setup pack |
|---|---|
| Dragon Ball — Story | [Dragon_Ball_-_Story Studio Setup.md](<Dragon_Ball_-_Story Studio Setup.md>) |
| Dragon Ball — RPG | [Dragon_Ball_-_RPG Studio Setup.md](<Dragon_Ball_-_RPG Studio Setup.md>) |

Shared theme: `Bots/Dragon Ball/Chat Theme/DB.Chat Theme.css`.


## Attack on Titan

| Bot | Studio setup pack |
|---|---|
| Attack on Titan — Story | [Attack_on_Titan_-_Story Studio Setup.md](<Attack_on_Titan_-_Story Studio Setup.md>) |
| Attack on Titan — RPG | [Attack_on_Titan_-_RPG Studio Setup.md](<Attack_on_Titan_-_RPG Studio Setup.md>) |

The AOT stylesheet is intentionally deferred until the final chat-theme phase. Do not create or mirror an AOT theme during source/card completion.
