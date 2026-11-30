# RPG / GoonPAI Catalogue — Repository Handoff

**Last synced:** 30 November 2026  
**Main source repository:** `Hollow-Equinox/RP-Bots-Full-Catalogue`  
**Dedicated WWM repository:** `Hollow-Equinox/Where-Winds-Meet-GoonPAI-lorebook`  
**Private reference repository:** `Hollow-Equinox/Extra-Files-Dump-Repo`

This document describes what is represented in GitHub and what was deliberately not copied from the previous local working directory. Re-read the live repository trees before continuing; do not rely on local temporary paths from another environment.

## Main catalogue contents

The main catalogue contains the active Character Card V2 exports, deployment lorebooks, bot-facing behaviour prompt text, chat themes/assets, project manifest, QA tools, project instructions, and current supporting text sources.

The six RPG card exports each contain their expanded Creator's Notes in `data.creator_notes`. Standalone HTML source copies are in `Bot Setup/Creator Notes/`. The current QA record, based on a direct read-back of the six card JSONs, is `Bot Setup/Creator Notes/Creator_Notes_QA.json`.

The six Creator's Notes contain approximately 3,279–3,773 plain-text words each, with 19–23 section headings and zero internal project revision labels. The six card JSONs were checked for valid JSON and label contamination. Their embedded Lorebook entry arrays were retained during the notes update.

Pure Harry Potter 1991 — RPG was directly checked and its complete card export contains zero occurrences of “Ancient Magic”. The 1890 and Hybrid HP configurations retain their applicable Ancient Magic material.

### Private user-sided master prompt text

These are the current player-side text sources. They are intended for the user's own context and must not be copied into deployed bot fields:

- `Bots/Generic/Behavior Prompts/Ge.User-Sided RPG Master Behavior Prompt.txt`
- `Bots/Genshin Impact/Behavior Prompts/GI.User-Sided RPG Master Behavior Prompt.txt`
- `Bots/Harry Potter/Behavior Prompts/HP.User-Sided RPG Master Behavior Prompt.txt`
- `Bots/Jujutsu Kaisen/Behavior Prompts/JJK.User-Sided RPG Master Behavior Prompt.txt`
- `Bots/My Hero Academia/Behavior Prompts/MHA.User-Sided RPG Master Behavior Prompt.txt`
- `Bots/Where Winds Meet/Behavior Prompts/WWM.User-Sided RPG Master Behavior Prompt.txt`

The first five include a player-only high-power starting block. The WWM master carries a cross-setting user-side starting rule and WWM-native procedures. None of these private grants should be copied to NPCs, canon characters, Character Cards, Creator's Notes, deployed System Prompts, or deployment Lorebooks.

### Project documentation and source material

Current textual companions for the project instructions, private source/dependency mapping, and release notes are under `Bot Setup/`. Current WWM and HP prompt-only source texts, Creator's Notes, naming policy, and static QA are also represented there.

Text companion files ending in `.docx.txt` are the current textual source when they disagree with the older binary `.docx` file beside them. The binary DOCX copies in the repository were not replaced during this sync because the GitHub file workflow available in the prior environment could not transfer their local binary bytes. Do not mistake those older DOCX binaries for the current text revision.

## Dedicated Where Winds Meet repository

The dedicated repository contains the matching WWM source set:

- `Deployment Lorebooks/WWM.RPG System Lorebook.json` — 229 entries.
- `Deployment Lorebooks/WWM.Universal Lorebook.json` — 209 entries.
- `Behavior Prompts/WWM.RPG Bot Behavior Prompt.txt` — bot-facing prompt.
- `Behavior Prompts/WWM.User-Sided RPG Master Behavior Prompt.txt` — private user-side master.

The same current WWM deployment Lorebooks and both behaviour prompt text sources are represented in the main catalogue under `Bots/Where Winds Meet/`. WWM Universal remains factual setting reference; do not move RPG mechanics into that Universal book.

## Private Lyozes reference material

Keep `Hollow-Equinox/Extra-Files-Dump-Repo` private. It contains the Lyozes saved-page reference, assets and screenshot used to understand the Creator's Notes example. Do not make this repository public.

The original MHTML capture and local rendered page images are not required as active catalogue files; the private reference repository already contains the saved-page HTML/assets and reference image.

## What was deliberately not copied from local scratch storage

The previous local runtime also contained temporary renders, page PNGs/montages, extracted HTML fragments, superseded WWM Lorebook drafts, and dated ZIP archives. These are not authoritative source files and were not copied wholesale.

In particular:
- The older catalogue ZIP is not a current repository snapshot and should not be used to replace the live main branch.
- The older WWM source bundle is superseded by the current 229-entry / 209-entry sources now committed to both repositories.
- The audited import ZIP is redundant with the individual current Character Card V2 JSON files in the main repository.
- The old QA report from the earlier November baseline is historical and is not the current release QA.
- The Studio copy-pack ZIP and complete project-documentation ZIP remain in the previous ChatGPT Library/local handoff artifacts; their useful text sources are represented individually where possible. Do not assume the ZIP archives themselves are in GitHub.

## Remaining verification / work

1. Re-read both GitHub trees and verify the four WWM files in the dedicated repository match the main catalogue.
2. Continue static QA on the six player-only starting packages, especially the setting-specific interpretation of JJK and MHA powers and the WWM progression model.
3. Re-check the HP campaign gating rules whenever prompts or card files change. Pure 1991 must remain free of Ancient Magic material.
4. If exact visual DOCX parity is required, replace the older binary DOCX files using the original current DOCX files from the user's Library or another local checkout. Until then, use the current `.docx.txt` companions as the source of truth.
5. Keep live GoonPAI imports, Studio checks, account checks, API permission checks and GLM/Kimi runtime playtests out of the routine checklist unless the user specifically requests a separate live task.

## Core rules

- No internal project revision/model numbers in active filenames, lorebook names, entry names, prompt titles, metadata, or deployed content.
- Keep prompts self-contained.
- Keep user-sided OP starts separate from deployed bot prompts and all NPC/canon characters.
- Keep pure HP 1991 isolated from Ancient Magic.
- Keep the private reference repository private.
- Do not add standalone assistant-created credits/source Markdown files to chat-theme folders.
