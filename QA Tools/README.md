# QA Tools

These tools perform static package checks only. They validate JSON parsing, lorebook metadata, required reference-index placement, manifests and SHA-256 checksums. They also enforce the 28,000-character maximum on the `data.system_prompt` field of every deployed bot-card JSON export. They do not run a live GoonPAI session, invoke a runtime model or perform a live chat test.

The 28,000-character effective-reading-window check applies to deployed card prompt fields, not authoring-master behaviour-prompt DOCX files or their text companions. GoonPAI field storage may allow a higher limit, but essential bot instructions must remain within the observed 28,000-character reading window. Keep those source masters intact unless an authoring limit is separately specified.

From the extracted catalogue root, run:

```powershell
python "QA Tools/run release qa.py"
```

Keep `Project Manifest.json`, `Project Manifest.sha256` and the lorebook split manifest in sync whenever files are changed. Regenerate the manifest checksum after modifying the project manifest.

MHA-specific checks also validate the integrated setting/system lorebook counts and hashes, Story/RPG attachment boundaries, and the behaviour-prompt DOCX/plain-text companion parity. These remain static package checks and do not substitute for a live GoonPAI test.

The static checks also enforce MHA-specific consistency: Quirk-only setting boundaries, Mana/resource defaults, no reference-index ownership grants, ordinary Earth-bound campaign scope, Global faction-scale ceiling, disabled fantasy dungeon modules, and the MHA override for the generic Permadeath / Return-by-Death toggle and dependent Sleep Point logging. These checks validate files and metadata; they do not establish live platform/model behaviour.

The package checks also validate the full MHA Story and RPG `chara_card_v2` exports, their nine alternate greetings, Lorebook attachment split, trackers, tag policy, and intentionally unassigned card images.


The 3 December Marvel/Dragon Ball catalogue candidate contains nineteen Character Card V2 exports (nine Story and ten RPG), nineteen bot-specific Studio setup packs and seven catalogue franchise chat themes. Marvel Story embeds the 97-entry factual book; Marvel RPG carries a 245-entry portability snapshot (97 Universal + 148 System), while Studio attaches the two source books separately. Nine RPG Creator's Notes HTML/card pairs are synchronized. The full Python release QA script is maintained for local execution; this working-source audit does not claim that it has been run here. WWM RPG receives a dedicated portability/source-split check: 435 embedded entries are marked as 209 Universal plus 226 System entries, while the two source Lorebooks remain separate Studio attachments. Its card prompt is checked against the 28,000-character effective reading window. Static checks do not verify the live Studio attachment state.

## Attack on Titan source/card integration

The current AOT candidate adds two Character Card V2 exports (Story and always-on RPG), two manual Studio setup packs, three behaviour-prompt files (including the private user-sided master), two source Lorebooks and a standalone RPG Creator's Notes HTML companion. The AOT Universal Lorebook has 108 entries; the RPG System Lorebook has 148 entries; the RPG card's embedded portability snapshot has 256 entries (108 + 148). AOT source checks keep Story and RPG attachments distinct, preserve the no-universal-Mana/Ki boundary, protect the private user-side master and require the four-part Section 20 footer in each RPG opening. AOT has no chat theme yet; its shared stylesheet is reserved for the final chat-theme phase. The candidate now contains 19 cards (nine Story, ten RPG), 19 Studio setup packs and seven shared franchise themes.

## Nested Lorebook metadata and prompt boundaries

The release QA cross-checks the nested setting/System/standalone Lorebook metadata in `Project Manifest.json` against the source files: paths, entry counts, byte sizes and recorded raw SHA-256 values. It includes the Harry Potter `file_sha256` map and the separate Dandy's World factual Story and RPG System books. Do not combine source Lorebooks or alter their attachment boundaries when repairing metadata.

The reported external-API user-side custom-prompt storage limit is 120,000 characters. The 28,000-character effective reading-window rule applies only to GoonPAI bot-side `data.system_prompt` fields. The effective reading behaviour of the user-side field has not been independently verified. Full user-sided master files are preserved as reference sources; any master exceeding 120,000 characters needs a separate deployment-ready derivative before direct field use.


Dragon Ball source candidate adds 121 factual Universal entries and 148 RPG System entries. Ki is distinct from Mana; finite Ki is tracked only where a character's established abilities and rules define a spendable reserve. The Story card should attach only the Universal source, and RPG attaches both separate sources with a 269-entry card portability snapshot. No live imports or runtime tests are claimed.


## Candidate opening-prompt checks

For the Marvel and Dragon Ball candidate cards, static QA checks the primary opening and all nine alternate greetings for an answerable player-facing question. RPG checks evaluate the narrative portion before the mandatory status footer. Example dialogue must also return the next move to the player. Dragon Ball checks additionally guard against duplicate generic closing paragraphs and an alternate greeting identical to the primary opening.
