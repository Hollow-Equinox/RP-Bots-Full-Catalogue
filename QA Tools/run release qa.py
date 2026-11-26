#!/usr/bin/env python3
"""Static structural QA for the RP Bots Full Catalogue.

This is package validation only. It does not run a live platform session, invoke runtime models or perform live chats.
Run from the extracted archive root:
    python "QA Tools/run release qa.py"
"""
from pathlib import Path
import hashlib, json, sys, re, zipfile, xml.etree.ElementTree as ET
ROOT = Path(__file__).resolve().parents[1]
errors=[]; checks=[]
manifest_path=ROOT/'Project Manifest.json'
try:
    manifest_data=json.loads(manifest_path.read_text(encoding='utf-8'))
except Exception as ex:
    manifest_data={}
    print('Could not read Project Manifest.json:', ex)
qa_policy=manifest_data.get('qa_policy', {})
max_entry_chars=int(qa_policy.get('max_lorebook_entry_characters', 12000))
max_entry_name_chars=int(qa_policy.get('max_lorebook_entry_name_characters', 200))
max_deployment_prompt_chars=int(qa_policy.get('max_deployment_prompt_characters', 24000))
def check(ok, label, detail=''):
    checks.append((label, bool(ok), detail))
    if not ok: errors.append((label, detail))
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()
# JSON syntax and metadata checks for every lorebook.
for p in sorted(ROOT.rglob('*.json')):
    try: data=json.loads(p.read_text(encoding='utf-8-sig'))
    except Exception as ex:
        check(False, f'JSON parse: {p.relative_to(ROOT)}', str(ex)); continue
    if not isinstance(data,list):
        # Manifests are objects; validate that they are JSON objects.
        check(isinstance(data,dict), f'JSON shape: {p.relative_to(ROOT)}', 'Expected array lorebook or object manifest')
        continue
    ids=[x.get('id') for x in data if isinstance(x,dict)]
    names=[x.get('name') for x in data if isinstance(x,dict)]
    check(len(ids)==len(data) and all(ids), f'IDs present: {p.name}')
    check(len(set(ids))==len(ids), f'Unique IDs: {p.name}')
    check(len(names)==len(data) and all(names), f'Names present: {p.name}')
    check(len(set(names))==len(names), f'Unique names: {p.name}')
    name_pattern=re.compile(r'^(?:Ge|HP|HBR|DW|MHA)\.\d{3} \| .+$')
    check(all(name_pattern.match(name or '') for name in names), f'Prefix.### entry naming: {p.name}')
    for x in data:
        if not isinstance(x,dict): continue
        check(bool(x.get('content')), f'Content: {p.name}/{x.get("name", "?")}')
        check(bool(x.get('key')) and bool(x.get('tags')), f'Keys/tags: {p.name}/{x.get("name", "?")}')
        check(x.get('enabled') is True, f'Enabled: {p.name}/{x.get("name", "?")}')
        check(len(x.get('name',''))<=max_entry_name_chars, f'Name length: {p.name}/{x.get("name", "?")}')
        check(len(x.get('content',''))<max_entry_chars or 'Standalone Master' in p.name, f'Entry body limit: {p.name}/{x.get("name", "?")}', f"{len(x.get('content',''))} chars; manifest limit {max_entry_chars}")
# HP RPG system contains the copied reference indexes and conditional list.
hp_sys=ROOT/manifest_data.get('system_lorebooks', {}).get('harry_potter', {}).get('path', 'Bots/Harry Potter/Deployment Lorebooks/HP.RPG System Lorebook.json')
if hp_sys.exists():
    data=json.loads(hp_sys.read_text(encoding='utf-8-sig'))
    names='\n'.join(x.get('name','') for x in data)
    content='\n'.join(x.get('content','') for x in data)
    required=['24a.00','24a.01','24a.11','24b.00','24b.01','24b.05','24d.00']
    check(all(any(r in n for n in names.splitlines()) for r in required), 'HP Ancient Magic index and interaction-matrix sections present')
    for phrase in ['GLOBAL PROHIBITION','PERSONAL ASSIGNMENT','CAMPAIGN ESTABLISHMENT','PERSONAL OPT-OUT','INDEX OWNERSHIP']:
        check(phrase in content, f'HP AM condition: {phrase}')
    check('COMPLETE ABILITY–MASTERY INTERACTION MATRIX' in content, 'HP System Lorebook preserves complete interaction matrix')
    check('24d. COMPLETE ABILITY–MASTERY INTERACTION MATRIX' in content, 'HP interaction matrix is assigned its 24d module heading')
# Generic System Lorebook retains its reference indexes.
ge_sys=ROOT/manifest_data.get('system_lorebooks', {}).get('generic', {}).get('path', 'Bots/Generic/Deployment Lorebooks/Ge.RPG System Lorebook.json')
if ge_sys.exists():
    data=json.loads(ge_sys.read_text(encoding='utf-8-sig'))
    names='\n'.join(x.get('name','') for x in data)
    check('24a.' in names and '24b.' in names and '24c.' in names, 'Generic reference indexes present')
# MHA source architecture, metadata, and companion-parity checks.
mha_arch=manifest_data.get('mha_setting_lorebooks', {})
mha_sys_meta=manifest_data.get('system_lorebooks', {}).get('my_hero_academia', {})
mha_prompt_meta=manifest_data.get('prompt_versions', {}).get('my_hero_academia', {})
mha_sys_rel=mha_arch.get('shared_mechanics_lorebook', {}).get('path', '')
mha_setting_rel=mha_arch.get('setting_reference', {}).get('path', '')
for rel, label, count_key in [
    (mha_sys_rel, 'MHA RPG System Lorebook', 'MHA.RPG System Lorebook.json'),
    (mha_setting_rel, 'MHA Universal Lorebook', 'MHA.Universal Lorebook.json'),
]:
    if rel:
        p=ROOT/rel
        check(p.exists(), f'{label} exists')
        if p.exists():
            try: data=json.loads(p.read_text(encoding='utf-8-sig'))
            except Exception as ex: data=[]; check(False, f'{label} JSON parse', str(ex))
            check(isinstance(data,list), f'{label} is a lorebook array')
            if isinstance(data,list):
                check(len(data)==int(mha_arch.get('entry_counts',{}).get(count_key,-1)), f'{label} entry count matches MHA manifest')
                check(sha(p)==mha_arch.get('file_sha256',{}).get(count_key), f'{label} hash matches MHA architecture manifest')
                check(all(re.match(r'^MHA\.\d{3} \| .+$', x.get('name','')) for x in data if isinstance(x,dict)), f'{label} uses MHA.### entry naming')
                if label == 'MHA Universal Lorebook':
                    check(all(x.get('id') == x.get('name','').split(' | ',1)[0] for x in data), 'MHA Universal Lorebook IDs match MHA.### names')
                    check(all(x.get('keysRaw','') == ', '.join(x.get('key',[])) and x.get('keywordsRaw','') == ', '.join(x.get('key',[])) for x in data), 'MHA Universal Lorebook raw trigger metadata matches keys')
                    check(all(all(k in x for k in ['activationMode','category','tags','groupWeight','keysRaw','keywordsRaw']) for x in data), 'MHA Universal Lorebook uses complete GoonPAI entry schema')
                    flat=[k.casefold() for x in data for k in x.get('key',[])]
                    check(len(flat)==len(set(flat)), 'MHA Universal Lorebook exact trigger keys are unique')
# The shared mechanics reference must match its top-level manifest record too.
if mha_sys_rel and (ROOT/mha_sys_rel).exists():
    mha_sys_data=json.loads((ROOT/mha_sys_rel).read_text(encoding='utf-8-sig'))
    check(mha_sys_meta.get('path')==mha_sys_rel, 'MHA system lorebook path agrees across manifests')
    check(int(mha_sys_meta.get('entries',-1))==len(mha_sys_data), 'MHA system lorebook count agrees across manifests')
    check(mha_sys_meta.get('sha256')==sha(ROOT/mha_sys_rel), 'MHA system lorebook hash agrees across manifests')
# MHA prompt DOCX/plain-text companion must remain synchronised.
if mha_prompt_meta.get('path') and mha_prompt_meta.get('text_path'):
    prompt_docx=ROOT/mha_prompt_meta['path']; prompt_txt=ROOT/mha_prompt_meta['text_path']
    check(prompt_docx.exists(), 'MHA RPG behaviour prompt exists')
    check(prompt_txt.exists(), 'MHA RPG behaviour prompt text companion exists')
    if prompt_docx.exists():
        check(mha_prompt_meta.get('sha256')==sha(prompt_docx), 'MHA prompt hash matches prompt metadata')
        check(int(mha_prompt_meta.get('size_bytes',-1))==prompt_docx.stat().st_size, 'MHA prompt size matches prompt metadata')
    if prompt_docx.exists() and prompt_txt.exists():
        try:
            with zipfile.ZipFile(prompt_docx) as z:
                xml=ET.fromstring(z.read('word/document.xml'))
            ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
            paragraphs=[]
            for para in xml.findall('.//w:body/w:p',ns):
                
                pieces=[]
                for node in para.iter():
                    if node.tag.endswith('}t'): pieces.append(node.text or '')
                    elif node.tag.endswith('}br') or node.tag.endswith('}cr'): pieces.append('\n')
                    elif node.tag.endswith('}tab'): pieces.append('\t')
                paragraphs.append(''.join(pieces))
            docx_body=' '.join(' '.join(paragraphs).split())
            txt_body=' '.join(prompt_txt.read_text(encoding='utf-8-sig').split())
            check(docx_body==txt_body, 'MHA prompt DOCX/text companion parity')
        except Exception as ex: check(False, 'MHA prompt DOCX/text companion parity', str(ex))
# MHA attachment policy: the Story bot gets factual setting data only; RPG gets both files.
loadouts=mha_arch.get('bot_loadouts',{})
story_loadout=loadouts.get('MHA_Story',[]); rpg_loadout=loadouts.get('MHA_RPG',[])
setting_name='MHA Universal Lorebook'
system_name='MHA RPG System Lorebook'
check(setting_name in story_loadout and system_name not in story_loadout, 'MHA Story loadout excludes RPG system lorebook')
check(setting_name in rpg_loadout and system_name in rpg_loadout, 'MHA RPG loadout includes system and setting lorebooks')
# MHA full bot exports: exact Story/RPG attachment split, card schema, and blank-image policy.
export_meta=manifest_data.get('mha_bot_exports', {}).get('bots', {})
for export_key, expected_name, expected_books, expected_count, is_rpg in [
    ('MHA_Story', 'My Hero Academia — Story', {'MHA Universal Lorebook'}, int(mha_arch.get('entry_counts',{}).get('MHA.Universal Lorebook.json', -1)), False),
    ('MHA_RPG', 'My Hero Academia — RPG', {'MHA RPG System Lorebook','MHA Universal Lorebook'}, int(mha_arch.get('entry_counts',{}).get('MHA.RPG System Lorebook.json', -1)) + int(mha_arch.get('entry_counts',{}).get('MHA.Universal Lorebook.json', -1)), True),
]:
    rel=export_meta.get(export_key, {}).get('path', '')
    p=ROOT/rel if rel else ROOT/'__missing_mha_export__'
    check(bool(rel) and p.exists(), f'{expected_name} export exists')
    if not p.exists():
        continue
    try:
        card=json.loads(p.read_text(encoding='utf-8-sig'))
        check(card.get('spec')=='chara_card_v2' and card.get('spec_version')=='2.0', f'{expected_name} uses chara_card_v2')
        data=card.get('data',{})
        check(data.get('name')==expected_name, f'{expected_name} name is correct')
        check(not any(k.lower() in {'avatar','image','image_url','portrait'} for k in data), f'{expected_name} image remains unassigned')
        greetings=data.get('alternate_greetings',[])
        check(len(greetings)==9, f'{expected_name} has nine alternate greetings')
        check(all('{{char}}' not in str(x) for x in greetings), f'{expected_name} greetings do not use char placeholder')
        check(all(not re.search(r'^[A-Z][^\n]{0,50}:', str(g).rstrip().split('\n')[-1]) and not str(g).rstrip().endswith(('”','\"')) for g in greetings), f'{expected_name} greetings end in narration, not spoken dialogue')
        check(all(len(str(x))>=1700 for x in greetings), f'{expected_name} greetings meet the expanded catalogue length baseline', str([len(str(x)) for x in greetings]))
        card_extensions=data.get('extensions',{})
        check('tags' not in data, f'{expected_name} omits Studio bot-level tags from import JSON')
        check('description' not in data.get('character_book',{}), f'{expected_name} omits Studio Lorebook summary from import JSON')
        check('goonpai' not in card_extensions, f'{expected_name} omits GoonPAI-only Studio metadata from import JSON')
        check(len(data.get('description',''))>=6000, f'{expected_name} has a full-length description', str(len(data.get('description',''))))
        check(len(data.get('personality',''))>=600, f'{expected_name} has a developed personality field', str(len(data.get('personality',''))))
        check(len(data.get('scenario',''))>=700, f'{expected_name} has a developed scenario field', str(len(data.get('scenario',''))))
        check(len(data.get('first_mes',''))>=1800, f'{expected_name} has a substantial first message', str(len(data.get('first_mes',''))))
        check(len(data.get('mes_example',''))>=1400, f'{expected_name} has expanded example dialogue', str(len(data.get('mes_example',''))))
        notes=data.get('creator_notes','')
        check(len(notes)>=7000 and '<div' in notes and 'style=' in notes, f'{expected_name} has substantial styled HTML Creator Notes', str(len(notes)))
        check('Kimi K3' in notes and 'GLM 5.3' in notes and 'SoundCloud' in notes and 'Georgia' in notes, f'{expected_name} Creator Notes include model, soundtrack and visual direction')
        check('{{char}}' not in data.get('mes_example',''), f'{expected_name} example dialogue does not use char placeholder')
        check(data.get('first_mes','').rstrip().endswith('?'), f'{expected_name} First Message ends with an answerable opening')
        check(data.get('mes_example','').rstrip().endswith('?'), f'{expected_name} Example Dialogue ends with an answerable opening')
        check(len(data.get('system_prompt',''))<=max_deployment_prompt_chars, f'{expected_name} system_prompt is within 24,000-character deployment limit', f"{len(data.get('system_prompt',''))} / {max_deployment_prompt_chars}")
        entries=data.get('character_book',{}).get('entries',[])
        check(len(entries)==expected_count, f'{expected_name} embedded Character Book entry count')
        check(len({e.get('id') for e in entries})==len(entries), f'{expected_name} embedded entry IDs are unique')
        check(len({e.get('name') for e in entries})==len(entries), f'{expected_name} embedded entry names are unique')
        books={e.get('extensions',{}).get('goonpai_book') for e in entries}
        check(books==expected_books, f'{expected_name} embeds the correct Lorebook loadout')
        check(all(e.get('enabled') is True for e in entries), f'{expected_name} embedded entries are enabled')
        if not is_rpg:
            check('RPG System Lorebook' not in data.get('system_prompt','') and all('RPG System Lorebook' not in e.get('extensions',{}).get('goonpai_book','') for e in entries), 'MHA Story excludes RPG system materials')
        else:
            check('MHA RPG System Lorebook' in data.get('system_prompt',''), 'MHA RPG prompt names its system Lorebook')
    except Exception as ex:
        check(False, f'{expected_name} export parse/schema', str(ex))
# Verify MHA embedded Story/RPG Character Book entries match the two source lorebooks, not just their counts.
if mha_setting_rel and (ROOT/mha_setting_rel).exists() and mha_sys_rel and (ROOT/mha_sys_rel).exists():
    setting_src=json.loads((ROOT/mha_setting_rel).read_text(encoding='utf-8-sig'))
    system_src=json.loads((ROOT/mha_sys_rel).read_text(encoding='utf-8-sig'))
    for export_key in ['MHA_Story','MHA_RPG']:
        rel=export_meta.get(export_key,{}).get('path','')
        cp=ROOT/rel if rel else ROOT/'__missing__'
        if not cp.exists(): continue
        c=json.loads(cp.read_text(encoding='utf-8-sig'))
        embedded=c.get('data',{}).get('character_book',{}).get('entries',[])
        if export_key=='MHA_Story':
            setting_embedded=embedded
            system_embedded=[]
        else:
            system_embedded=embedded[:len(system_src)]
            setting_embedded=embedded[len(system_src):]
        check(len(setting_embedded)==len(setting_src), f'{export_key} embeds full current MHA Universal Lorebook')
        check(all(e.get('content')==src.get('content') and e.get('key')==src.get('key') and e.get('tags')==src.get('tags') for e,src in zip(setting_embedded,setting_src)), f'{export_key} embedded Universal entries match source content/keys/tags')
        if export_key=='MHA_RPG':
            check(len(system_embedded)==len(system_src), 'MHA_RPG embeds full current MHA RPG System Lorebook')
            check(all(e.get('content')==src.get('content') and e.get('key')==src.get('key') and e.get('tags')==src.get('tags') for e,src in zip(system_embedded,system_src)), 'MHA_RPG embedded system entries match source content/keys/tags')
# Key MHA overrides are present in both the behaviour prompt and the system lorebook.
if mha_sys_rel and (ROOT/mha_sys_rel).exists():
    mha_content='\n'.join(x.get('content','') for x in mha_sys_data)
    check('0/0 (Not Applicable)' in mha_content, 'MHA system lorebook disables Mana')
    check('MHA Starting Resource Grant' in mha_content, 'MHA system lorebook reconciles starting resource totals')
    check('Mana-regeneration bonus and Willpower' in mha_content, 'MHA system lorebook disables Mana-only stat effects')

# MHA-specific semantic safeguards: catch inherited mechanics that can silently contradict the setting.
if mha_prompt_meta.get('text_path') and (ROOT/mha_prompt_meta['text_path']).exists():
    mha_prompt_text=(ROOT/mha_prompt_meta['text_path']).read_text(encoding='utf-8-sig')
    check('MHA override: ordinary MHA continuity does not use Return-by-Death' in mha_prompt_text, 'MHA prompt overrides inherited Return-by-Death toggle')
    check('Disabling this toggle does not create or imply Return-by-Death' in mha_prompt_text, 'MHA prompt prevents disabled-toggle rollback contradiction')
    check('Permanent death or another irreversible outcome remains confirmation-gated' in mha_prompt_text, 'MHA prompt preserves confirmation gate for irreversible outcomes')
    check('do not roll back time or restore a checkpoint' in mha_prompt_text, 'MHA prompt defeat procedure forbids ordinary timeline rollback')
    check('only if that mechanic has been explicitly authorised for a crossover or alternate-universe premise and enabled' in mha_prompt_text, 'MHA prompt conditions Sleep Point checkpoints on explicit AU/crossover')
    check('MHA Starting Resource Grant' in mha_prompt_text and '0/0 (Not Applicable)' in mha_prompt_text, 'MHA prompt reconciles Health/Stamina defaults and Mana')
    check('Default MHA campaigns remain Earth-bound' in mha_prompt_text, 'MHA prompt establishes Earth-bound default')
    check('Global is the upper bound in ordinary MHA continuity' in mha_prompt_text, 'MHA prompt limits ordinary faction scope to Global')
    check('Reference indexes are examples only and never grant ownership' in mha_prompt_text, 'MHA prompt prevents reference-index ownership grants')
    check('HP adaptation' not in mha_prompt_text and 'Harry Potter' not in mha_prompt_text, 'MHA prompt contains no HP-setting residue')
    check('when disabled, defeat never risks a true permanent end' not in mha_prompt_text, 'MHA prompt removes contradictory generic death toggle')
if mha_sys_rel and (ROOT/mha_sys_rel).exists():
    by_name={x.get('name',''):x.get('content','') for x in mha_sys_data}
    def entry_body(prefix):
        return next((v for k,v in by_name.items() if k.startswith(prefix)), '')
    check('MHA override: ordinary MHA continuity does not use Return-by-Death' in entry_body('MHA.062 |'), 'MHA lorebook overrides inherited Return-by-Death toggle')
    check('Disabling this toggle does not create or imply Return-by-Death' in entry_body('MHA.062 |'), 'MHA lorebook removes disabled-toggle rollback contradiction')
    check('do not roll back time or restore a checkpoint' in entry_body('MHA.034 |'), 'MHA lorebook defeat procedure forbids ordinary timeline rollback')
    check('only if that mechanic has been explicitly authorised for a crossover or alternate-universe premise and enabled' in entry_body('MHA.046 |'), 'MHA lorebook conditions Sleep Point checkpoints on explicit AU/crossover')
    check('Global is the upper bound in ordinary MHA continuity' in entry_body('MHA.142 |'), 'MHA lorebook limits ordinary faction scope to Global')
    check('Default MHA campaigns remain Earth-bound' in entry_body('MHA.001 |'), 'MHA lorebook establishes Earth-bound default')
    check('granted merely by appearing in a reference index' in entry_body('MHA.020 |'), 'MHA lorebook prevents reference-index ownership grants')
    check('Instant Dungeons — Not Applicable in ordinary MHA continuity' in entry_body('MHA.050 |'), 'MHA lorebook disables system-generated dungeons')
    check('HP adaptation' not in mha_content and 'Harry Potter' not in mha_content, 'MHA system lorebook contains no HP-setting residue')
    check('when disabled, defeat never risks a true permanent end' not in mha_content, 'MHA lorebook removes contradictory generic death toggle')
# The factual MHA reference must remain separate from executable RPG mechanics.
if mha_setting_rel and (ROOT/mha_setting_rel).exists():
    setting_data=json.loads((ROOT/mha_setting_rel).read_text(encoding='utf-8-sig'))
    setting_content='\n'.join(x.get('content','') for x in setting_data)
    check(len(setting_data)==int(mha_arch.get('entry_counts',{}).get('MHA.Universal Lorebook.json',-1)), 'MHA Universal Lorebook count matches manifest')
    check(len(setting_data)>=250, 'MHA Universal Lorebook has expanded reference coverage', f'{len(setting_data)} entries')
    check('Skill Challenge' not in setting_content and 'Character Level' not in setting_content and 'RPG System' not in setting_content, 'MHA Universal Lorebook remains factual, not an RPG mechanics file')


# Studio-side settings are intentionally documented separately where Character Card V2 has no standard field.
studio_setup_rel=manifest_data.get('mha_bot_exports',{}).get('studio_setup_file','Bot Setup/MHA Studio Setup.md')
studio_setup_path=ROOT/studio_setup_rel
check(studio_setup_path.exists(), 'MHA Studio settings companion exists')
if studio_setup_path.exists():
    studio_setup_text=studio_setup_path.read_text(encoding='utf-8-sig')
    check('Allow readers to use their own API key' in studio_setup_text and '**ON**' in studio_setup_text, 'MHA Studio settings allow reader-supplied API keys')
    check('Character Sheet (`tracker_sheet`) — **OFF**' in studio_setup_text, 'MHA Story Character Sheet is OFF like the existing Story bots')
    check('Character Sheet (`tracker_sheet`) — **ON**' in studio_setup_text, 'MHA RPG Character Sheet is ON like the existing RPG bots')
    check('Extra Sheet Entries**, **Custom Blocks**, and **Starting Values** completely empty' in studio_setup_text, 'MHA Story and RPG have no custom sheet entries, custom blocks or starting values')
    check('Do not add a custom list of Character Sheet fields' in studio_setup_text, 'MHA RPG does not invent custom Character Sheet fields')
    check('Open-ended, character-driven My Hero Academia Story Mode.' in studio_setup_text, 'MHA Story tagline is supplied in the Studio copy pack')
    check('An always-on My Hero Academia RPG.' in studio_setup_text, 'MHA RPG tagline is supplied in the Studio copy pack')
    check('Factual My Hero Academia setting reference with 258 entries' in studio_setup_text and 'Combined RPG deployment reference with 423 entries' in studio_setup_text, 'MHA Lorebook summaries are supplied in the Studio copy pack')
    check(all(t in studio_setup_text for t in ['action','adventure','scenario','slice-of-life','superhero','anime','RPG','Game']), 'MHA bot-level tag selections are supplied in the Studio copy pack')
    check('#F2E9DF' in studio_setup_text and '#C28B63' in studio_setup_text and '#1E3554' in studio_setup_text and '#FFF4E8' in studio_setup_text and '#C27B5D' in studio_setup_text and '#4F9DCE' in studio_setup_text, 'MHA Studio Look palettes are specified')
    check('Reader-supplied custom API-key access is ON' in (ROOT/'Bot Setup/GoonPAI Bot Creation Master Instructions.docx.txt').read_text(encoding='utf-8'), 'Master Instructions preserve reader-supplied API-key access ON')
    master_pack=(ROOT/'Bot Setup/GoonPAI Bot Creation Master Instructions.docx.txt').read_text(encoding='utf-8')
    check('omit `data.tags` entirely' in master_pack and 'omit `data.character_book.description` entirely' in master_pack and 'omit the whole `data.extensions.goonpai` block' in master_pack, 'Master Instructions mandate manual-only tagline, tags and Lorebook summaries')
    check('Safe / general-audience' in studio_setup_text and 'Private' in studio_setup_text, 'MHA Studio safety and privacy settings are specified')
    check('SoundCloud' in studio_setup_text and 'Quintuble' in studio_setup_text and 'HERO A' in studio_setup_text, 'MHA SoundCloud soundtrack recommendations are specified')
    check('Kimi K3' in studio_setup_text and 'GLM 5.3' in studio_setup_text, 'MHA runtime model suggestions are specified')
    check('Georgia' in studio_setup_text and '#1E3554' in studio_setup_text and '#4F9DCE' in studio_setup_text, 'MHA visual themes and typography are specified')
    check('avatar is intentionally empty' in studio_setup_text.lower(), 'MHA avatar import remains intentionally empty')
# Franchise-wide MHA chat theme: one shared stylesheet, optional source links, no generated/embedded artwork.
theme_meta=manifest_data.get('chat_themes',{}).get('themes',{}).get('my_hero_academia',{})
theme_css_rel=theme_meta.get('css_path','Bots/My Hero Academia/Chat Theme/MHA.Chat Theme.css')
theme_src_rel=theme_meta.get('background_sources_path','Bots/My Hero Academia/Chat Theme/MHA.Chat Theme Background Sources.md')
theme_css_path=ROOT/theme_css_rel
theme_src_path=ROOT/theme_src_rel
check(theme_css_path.exists(), 'MHA franchise-wide chat theme CSS exists')
check(theme_src_path.exists(), 'MHA existing background image source list exists')
if theme_css_path.exists():
    css=theme_css_path.read_text(encoding='utf-8')
    check(len(css)<20000, 'MHA chat theme CSS is below 20,000 characters', f'{len(css)} characters')
    check(':root' in css and '[data-theme="light"]' in css, 'MHA chat theme defines dark and light palettes')
    check('url(' not in css.lower() and '@import' not in css.lower() and '@font-face' not in css.lower() and '@media' not in css.lower(), 'MHA chat theme CSS contains no prohibited image imports or at-rules')
    try:
        import tinycss2
        allowed_props=set('color background background-color background-image background-position background-size background-repeat background-clip -webkit-background-clip -webkit-text-fill-color border border-color border-width border-style border-radius border-top border-right border-bottom border-left border-top-color border-right-color border-bottom-color border-left-color outline outline-color outline-width outline-style outline-offset box-shadow text-shadow font-family font-size font-weight font-style font-variant letter-spacing line-height text-transform text-decoration text-decoration-color text-decoration-line text-decoration-style text-decoration-thickness text-underline-offset opacity accent-color caret-color color-scheme filter backdrop-filter transform animation transition'.split())
        allowed_classes={'btn','btn-primary','btn-quiet','field','chip','chip-on','toggle','check','range','headline','label-mono','rp-text','rp-speech','rp-action','rp-thought','rp-quote','rp-heading','turn-root','turn-name','bubble','gp-sidebar','gp-topbar','gp-tabbar','gp-main','gp-card','gp-chat-header','composer'}
        nodes=tinycss2.parse_stylesheet(css,skip_whitespace=True,skip_comments=True)
        sel_ok=True; props_ok=True; at_ok=True
        for node in nodes:
            if node.type=='at-rule':
                at_ok = at_ok and node.lower_at_keyword=='keyframes'
                continue
            if node.type!='qualified-rule':
                continue
            selector=tinycss2.serialize(node.prelude).strip()
            for item in selector.split(','):
                item=item.strip()
                if item in {':root','[data-theme="light"]'}: continue
                import re as _re
                m=_re.fullmatch(r'(\.[a-z-]+)(?:\s+(\.[a-z-]+))?(?::(?:hover|focus-within|focus-visible))?(?:::(?:placeholder|selection|before|after))?',item)
                if not m or any(x[1:] not in allowed_classes for x in m.groups() if x):
                    sel_ok=False
            decls=tinycss2.parse_declaration_list(node.content,skip_whitespace=True,skip_comments=True)
            for decl in decls:
                if decl.type=='declaration' and decl.lower_name not in allowed_props and decl.lower_name not in {'--color-page','--color-surface','--color-raised','--color-line','--color-ink','--color-muted','--color-accent','--color-accent-ink','--color-accent-soft','--color-mint','--color-warn','--radius-panel','--radius-control','--font-display','--font-body','--font-mono','--rp-speech','--rp-action','--rp-thought'}:
                    props_ok=False
        check(sel_ok, 'MHA chat theme CSS uses only allowed selectors')
        check(props_ok, 'MHA chat theme CSS uses only allowed properties')
        check(at_ok, 'MHA chat theme CSS uses no unsupported at-rules')
    except Exception as ex:
        check(False, 'MHA chat theme CSS sanitizer parsing', str(ex))
if theme_src_path.exists():
    t=theme_src_path.read_text(encoding='utf-8')
    check('BackgroundsAcademia' in t and 'The Daily Fandom' in t, 'MHA theme background candidates have source/creator records')
    check('no image bytes are included' in t and 'do not re-upload' in t, 'MHA theme source notes distinguish links from packaged images')
check(theme_meta.get('shared_by')==['My Hero Academia — Story','My Hero Academia — RPG'], 'MHA chat theme is one franchise-wide shared theme')
check(theme_meta.get('background_images_packaged')==[], 'MHA theme manifest does not claim un-packaged background files')

# Enforce the deployment prompt limit across every exported bot card, not only named projects.
card_paths=sorted(ROOT.glob('Bots/**/Full bot .json exports/*.json'))
check(len(card_paths)==8, 'Expected eight deployed bot card exports', f'{len(card_paths)} found')
for card_path in card_paths:
    try:
        card=json.loads(card_path.read_text(encoding='utf-8-sig'))
        prompt=card.get('data',{}).get('system_prompt','')
        check(isinstance(prompt,str) and bool(prompt), f'Deployment prompt present: {card_path.name}')
        check(isinstance(prompt,str) and len(prompt)<=max_deployment_prompt_chars, f'Deployment prompt within 24,000-character cap: {card_path.name}', f'{len(prompt) if isinstance(prompt,str) else "non-string"} / {max_deployment_prompt_chars}')
    except Exception as ex:
        check(False, f'Deployment card parse: {card_path.name}', str(ex))
# The three HP RPG prompts delegate large AM indexes and the complete matrix to the attached mechanics lorebook.
for card_path in sorted((ROOT/'Bots/Harry Potter/Full bot .json exports').glob('*RPG.json')):
    card=json.loads(card_path.read_text(encoding='utf-8-sig'))
    prompt=card.get('data',{}).get('system_prompt','')
    check('185 entries' in prompt and '24d' in prompt, f'HP RPG prompt references the 185-entry mechanics lorebook and 24d matrix: {card_path.name}')
    check('184 entries total' not in prompt and 'prompt-only reference index' not in prompt, f'HP RPG prompt has no stale index count or prompt-only reference: {card_path.name}')

# Project manifest and checksum.
manifest=manifest_path; checksum=ROOT/'Project Manifest.sha256'
if manifest.exists() and checksum.exists():
    expected=checksum.read_text(encoding='utf-8').strip().split()[0]
    check(sha(manifest)==expected, 'Project manifest SHA-256')
    try: m=json.loads(manifest.read_text(encoding='utf-8'))
    except Exception as ex: check(False,'Project manifest parse',str(ex)); m={}
    for item in m.get('files',[]):
        p=ROOT/item['path']
        check(p.exists(), f'Manifest file exists: {item["path"]}')
        if p.exists(): check(sha(p)==item['sha256'], f'Manifest file hash: {item["path"]}')
# Standing instructions and QA materials must not pin a release/model version.
version_pattern=re.compile(r"\b(?:Model|Revision|Rev\.?)\s*#?\s*\d+\b|\bSystem\s+Model\s*\d+\b|\b20\d{2}[-/]\d{2}[-/]\d{2}\b", re.I)
def docx_plain_text(path):
    try:
        with zipfile.ZipFile(path) as z:
            xml=ET.fromstring(z.read("word/document.xml"))
        ns={"w":"http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        return "\n".join(t.text or "" for t in xml.findall(".//w:t", ns))
    except Exception as ex:
        return f"[DOCX TEXT READ ERROR: {ex}]"
neutral_docs=[
    ROOT/"Bot Setup/RPG File Creation Master Instructions.docx",
    ROOT/"Bot Setup/GoonPAI Bot Creation Master Instructions.docx",
    ROOT/"Bot Setup/RPG Private Source and Dependency Mapping.docx",
    ROOT/"Bot Setup/RPG Project Release Notes.docx",
    ROOT/"QA Tools/README.md",
    ROOT/"QA Tools/run release qa.py",
]
for neutral_path in neutral_docs:
    if neutral_path.suffix.lower()==".docx":
        body=docx_plain_text(neutral_path)
    else:
        body=neutral_path.read_text(encoding="utf-8") if neutral_path.exists() else ""
    check(neutral_path.exists(), f"Version-neutral support file exists: {neutral_path.relative_to(ROOT)}")
    check(not version_pattern.search(body), f"Version-neutral support file has no release/model identifiers: {neutral_path.relative_to(ROOT)}")
print(f'Static QA: {sum(ok for _,ok,_ in checks)}/{len(checks)} checks passed; {len(errors)} failures.')
for label,ok,detail in checks:
    if not ok: print('FAIL:',label,detail)
print('Note: this script does not test live GoonPAI/model runtime behaviour.')
sys.exit(1 if errors else 0)
