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
max_deployment_prompt_chars=int(qa_policy.get('max_deployment_prompt_characters', 28000))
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
    name_pattern=re.compile(r'^(?:Ge|GI|HP|HBR|DW|MHA|JJK|MAR|DB)\.\d{3} \| .+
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
# Dandy's World is maintained as source-only factual and mechanics Lorebooks.
dw_meta=manifest_data.get('system_lorebooks', {}).get('dandys_world', {})
dw_sys_rel=dw_meta.get('path', "Bots/Dandy's World/Deployment Lorebooks/DW.RPG System Lorebook.json")
dw_story_rel=manifest_data.get('dandys_world_source_audit', {}).get('story_lorebook_path', "Bots/Dandy's World/DW.Dandys World Story Lorebook.json")
dw_sys_path=ROOT/dw_sys_rel
dw_story_path=ROOT/dw_story_rel
if dw_sys_path.exists():
    dw_system=json.loads(dw_sys_path.read_text(encoding='utf-8-sig'))
    check(len(dw_system.get('entries',[]))==int(dw_meta.get('entries',-1)), 'Dandy RPG System Lorebook entry count matches manifest')
    dw_text='\n'.join(e.get('content','') for e in dw_system.get('entries',[]))
    check('1 December 2026 at 01:58 UTC' in dw_text and 'no public patch notes' in dw_text, 'Dandy RPG System records the unclassified 1 December build without inferring mechanics')
else:
    check(False, 'Dandy RPG System Lorebook exists')
if dw_story_path.exists():
    dw_story=json.loads(dw_story_path.read_text(encoding='utf-8-sig'))
    check(len(dw_story)==int(manifest_data.get('dandys_world_source_audit',{}).get('story_lorebook_entries',-1)), 'Dandy Story Lorebook entry count matches manifest')
    dw_patch=next((e for e in dw_story if e.get('name','').startswith('DW.157 |')), {})
    check('1 December 2026 at 01:58 UTC' in dw_patch.get('content','') and 'no public patch notes' in dw_patch.get('content',''), 'Dandy Story patch-history entry records the unclassified 1 December build')
else:
    check(False, 'Dandy Story Lorebook exists')
# Non-hybrid 1991 HP configuration must not mention special systems or other campaign eras.
hp_1991_system_text=json.dumps(safe_entries,ensure_ascii=False)
check(not re.search(r'ancient magic|ancient mana|hogwarts legacy|hybrid timeline',hp_1991_system_text,re.I), 'HP 1991-safe System has no special-system or cross-era references')
hp_1991_rpg_prompt=ROOT/'Bots/Harry Potter/Behavior Prompts/HP.1991 RPG Full Behavior Prompt.txt'
if hp_1991_rpg_prompt.exists():
    check(not re.search(r'ancient magic|ancient mana|hogwarts legacy|hybrid timeline',hp_1991_rpg_prompt.read_text(encoding='utf-8'),re.I), 'HP 1991 RPG behavior prompt has no special-system or cross-era references')
hp_1991_story_prompt=ROOT/'Bots/Harry Potter/Behavior Prompts/HP.1991 Story Full Behavior Prompt.txt'
if hp_1991_story_prompt.exists():
    check(not re.search(r'ancient magic|ancient mana|hogwarts legacy|hybrid timeline',hp_1991_story_prompt.read_text(encoding='utf-8'),re.I), 'HP 1991 Story behavior prompt has no special-system or cross-era references')
for hp_1991_setup_rel in (
    'Bot Setup/Harry_Potter_1991_-_RPG Studio Setup.md',
    'Bot Setup/Harry_Potter_1991_-_Story Studio Setup.md',
):
    hp_1991_setup_path=ROOT/hp_1991_setup_rel
    if hp_1991_setup_path.exists():
        check(not re.search(r'ancient magic|ancient mana|hogwarts legacy|hybrid timeline',hp_1991_setup_path.read_text(encoding='utf-8'),re.I), f'HP 1991 Studio setup has no special-system or cross-era references: {hp_1991_setup_path.name}')
# The 1991 standalone HP setting master is self-contained and contains no cross-setting special-system references.
hp_1991_standalone_rel='Bots/Harry Potter/Standalone Master Lorebooks/HP.Original Timeline (1991) Standalone Master Lorebook.json'
hp_1991_standalone_path=ROOT/hp_1991_standalone_rel
if hp_1991_standalone_path.exists():
    hp_1991_standalone=json.loads(hp_1991_standalone_path.read_text(encoding='utf-8-sig'))
    check(len(hp_1991_standalone)==473, 'HP 1991 standalone master retains 473 entries', str(len(hp_1991_standalone)))
    hp_1991_standalone_text=json.dumps(hp_1991_standalone,ensure_ascii=False)
    check(not re.search(r'ancient magic|ancient mana|hogwarts legacy|hybrid timeline',hp_1991_standalone_text,re.I), 'HP 1991 standalone master contains no special-system or cross-setting references')
else:
    check(False, 'HP 1991 standalone master exists')

# Shared factual references used by non-hybrid 1991 must also remain period-safe.
for hp_1991_fact_rel, hp_1991_fact_label in (
    ('Bots/Harry Potter/Deployment Lorebooks/HP.Original Timeline (1991) Lorebook.json', 'HP 1991 factual timeline Lorebook'),
    ('Bots/Harry Potter/Deployment Lorebooks/HP.Universal Lorebook.json', 'HP shared Universal Lorebook'),
    ('Bots/Harry Potter/Full bot .json exports/Harry Potter 1991 — Story.json', 'HP 1991 Story card'),
):
    hp_1991_fact_path=ROOT/hp_1991_fact_rel
    if hp_1991_fact_path.exists():
        hp_1991_fact_data=json.loads(hp_1991_fact_path.read_text(encoding='utf-8-sig'))
        check(not re.search(r'ancient magic|ancient mana|hogwarts legacy|hybrid timeline',json.dumps(hp_1991_fact_data,ensure_ascii=False),re.I), f'{hp_1991_fact_label} contains no special-system or cross-era references')
    else:
        check(False, f'{hp_1991_fact_label} exists')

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
        check(len(data.get('system_prompt',''))<=max_deployment_prompt_chars, f'{expected_name} system_prompt is within the 28,000-character effective-reading window', f"{len(data.get('system_prompt',''))} / {max_deployment_prompt_chars}")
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


# All seventeen bots have independent, manually applied Studio setup packs.
setup_packs=manifest_data.get('studio_setup_packs',{})
expected_setup_bots=[
    ('Genshin_Story','Genshin Impact — Story',False),
    ('Genshin_RPG','Genshin Impact — RPG',True),
    ('HP_1991_Story','Harry Potter 1991 — Story',False),
    ('HP_1991_RPG','Harry Potter 1991 — RPG',True),
    ('HP_1890_Story','Hogwarts Legacy 1890 — Story',False),
    ('HP_1890_RPG','Hogwarts Legacy 1890 — RPG',True),
    ('HP_Hybrid_Story','Harry Potter Hybrid 1991 — Story',False),
    ('HP_Hybrid_RPG','Harry Potter Hybrid 1991 — RPG',True),
    ('JJK_Story','Jujutsu Kaisen — Story',False),
    ('JJK_RPG','Jujutsu Kaisen — RPG',True),
    ('MHA_Story','My Hero Academia — Story',False),
    ('MHA_RPG','My Hero Academia — RPG',True),
    ('WWM_RPG','Where Winds Meet — RPG',True),
    ('Marvel_Story','Marvel — Story',False),
    ('Marvel_RPG','Marvel — RPG',True),
    ('Dragon_Ball_Story','Dragon Ball — Story',False),
    ('Dragon_Ball_RPG','Dragon Ball — RPG',True),
]
check(len(setup_packs)==17, 'Manifest lists all seventeen bot-specific Studio setup packs', str(len(setup_packs)))
index_rel=manifest_data.get('studio_setup_pack_index','Bot Setup/GoonPAI Studio Setup Packs - Index.md')
index_path=ROOT/index_rel
check(index_path.exists(), 'Studio setup pack index exists')
if index_path.exists():
    index_text=index_path.read_text(encoding='utf-8-sig')
    check(all(Path(rel).name in index_text for rel in setup_packs.values()), 'Studio setup index links every bot-specific pack')
for key, expected_name, is_rpg in expected_setup_bots:
    rel=setup_packs.get(key,'')
    pack_path=ROOT/rel if rel else ROOT/'__missing_studio_pack__'
    check(bool(rel) and pack_path.exists(), f'{expected_name} Studio setup pack exists')
    if not pack_path.exists():
        continue
    pack=pack_path.read_text(encoding='utf-8-sig')
    check(f'# {expected_name} — GoonPAI Studio Setup and Copy Pack' in pack, f'{expected_name} pack identity matches')
    tagline_match=re.search(r'\*\*Public tagline\*\*.*?\x60\x60\x60text\n(.*?)\n\x60\x60\x60',pack,re.S)
    check(bool(tagline_match), f'{expected_name} has a standalone tagline block')
    if tagline_match:
        check(len(tagline_match.group(1))<=200, f'{expected_name} tagline is within 200 characters', str(len(tagline_match.group(1))))
    tag_match=re.search(r'\*\*Tags\*\*\s+\x60\x60\x60text\n(.*?)\n\x60\x60\x60',pack,re.S)
    check(bool(tag_match), f'{expected_name} has an ordered Studio tag block')
    tags=[x.strip() for x in tag_match.group(1).splitlines() if x.strip()] if tag_match else []
    if is_rpg:
        check(2<=len(tags)<=12 and tags[-2:]==['RPG','Game'], f'{expected_name} RPG tag slots end in RPG and Game', str(tags))
    else:
        check(len(tags)<=10 and 'RPG' not in tags and 'Game' not in tags, f'{expected_name} Story tags leave RPG-reserved slots unused', str(tags))
    summary_match=re.search(r'\*\*Lorebook summary\*\*.*?\x60\x60\x60text\n(.*?)\n\x60\x60\x60',pack,re.S)
    check(bool(summary_match), f'{expected_name} has a Lorebook summary block')
    if summary_match:
        check(len(summary_match.group(1))<=600, f'{expected_name} primary Lorebook summary is within 600 characters', str(len(summary_match.group(1))))
    for alt_summary in re.findall(r'\*\*Alternative Lorebook summary.*?\x60\x60\x60text\n(.*?)\n\x60\x60\x60',pack,re.S):
        check(len(alt_summary)<=600, f'{expected_name} alternate Lorebook summary is within 600 characters', str(len(alt_summary)))
    refs=re.findall(r'- \x60(.+?\.json)\x60 — \d+ entries',pack)
    check(bool(refs), f'{expected_name} documents its exact Lorebook attachment files')
    for rel_ref in refs:
        check((ROOT/rel_ref).exists(), f'{expected_name} attachment exists: {rel_ref}')

    if key=='WWM_RPG':
        check('226 entries' in pack and '209 entries' in pack, f'{expected_name} names its 226-entry System and 209-entry Universal source books')
    sheet_match=re.search(r'\*\*Character Sheet.*?\*\*\s+\x60\x60\x60text\n(ON|OFF)\n\x60\x60\x60',pack,re.S)
    check(bool(sheet_match), f'{expected_name} Character Sheet state is specified')
    if sheet_match:
        check(sheet_match.group(1)==('ON' if is_rpg else 'OFF'), f'{expected_name} Character Sheet matches Story/RPG policy')
    for key_name in ['Bonds','Scene / World','People / Cast','Choices']:
        check(key_name in pack, f'{expected_name} specifies {key_name}')
    check('Allow readers to use their own API key: ON' in pack, f'{expected_name} records reader-supplied API-key access ON')
    check('Georgia, serif' in pack and '**Name font**' in pack and 'Serif' in pack, f'{expected_name} preserves Creator Notes and Serif Look guidance')
    check('Private' in pack and 'OFF' in pack and 'Show Lorebook entries publicly' in pack, f'{expected_name} records privacy controls')
    check('fta/kimi/k3' in pack and 'fta/zai/glm-5.3' in pack, f'{expected_name} includes both runtime model identifiers')
    if key in {'WWM_RPG','Marvel_Story','Marvel_RPG','Dragon_Ball_Story','Dragon_Ball_RPG'}:
        check(bool(re.search(r'\*\*Theme song\*\*.*?SoundCloud only',pack,re.S)) and ('leave blank until a suitable SoundCloud track has been verified' in pack or 'unassigned until a real SoundCloud track is confirmed' in pack), f'{expected_name} keeps an unverified SoundCloud theme unassigned')
        check('Do not substitute Spotify, Apple Music, YouTube' in pack, f'{expected_name} does not substitute non-SoundCloud music services')
    else:
        check(bool(re.search(r'https?://(?:m\.)?soundcloud\.com/',pack)), f'{expected_name} uses a SoundCloud theme song link')
    check('data.tags' in pack and 'data.character_book.description' in pack and 'data.extensions.goonpai' in pack, f'{expected_name} documents V2 / Studio field separation')
    check('never claim that a studio-only setting has been applied' in pack.lower(), f'{expected_name} distinguishes intended settings from live platform state')
# Master-instruction guardrails for manual Studio metadata and reader-supplied keys remain active.
master_pack=(ROOT/'Bot Setup/GoonPAI Bot Creation Master Instructions.docx.txt').read_text(encoding='utf-8')
check('Reader-supplied custom API-key access is ON' in master_pack, 'Master Instructions preserve reader-supplied API-key access ON')
check('omit data.tags entirely' in master_pack and 'omit data.character_book.description entirely' in master_pack and 'omit the whole data.extensions.goonpai block' in master_pack, 'Master Instructions mandate manual-only tagline, tags and Lorebook summaries')

# Franchise-wide MHA chat theme: one shared stylesheet, optional source links, no generated/embedded artwork.
theme_meta=manifest_data.get('chat_themes',{}).get('themes',{}).get('my_hero_academia',{})
theme_css_rel=theme_meta.get('css_path','Bots/My Hero Academia/Chat Theme/MHA.Chat Theme.css')
theme_src_rel=theme_meta.get('background_sources_path')
theme_css_path=ROOT/theme_css_rel
check(theme_css_path.exists(), 'MHA franchise-wide chat theme CSS exists')
check(not theme_src_rel, 'MHA source links remain in the project manifest without a separate .md source note')
if theme_css_path.exists():
    css=theme_css_path.read_text(encoding='utf-8')
    check(len(css)<20000, 'MHA chat theme CSS is below 20,000 characters', f'{len(css)} characters')
    check(':root' in css and '[data-theme="light"]' in css, 'MHA chat theme defines dark and light palettes')
    check('url(' not in css.lower() and '@import' not in css.lower() and '@font-face' not in css.lower() and '@media' not in css.lower(), 'MHA chat theme CSS contains no prohibited image imports or at-rules')
check(theme_meta.get('shared_by')==['My Hero Academia — Story','My Hero Academia — RPG'], 'MHA chat theme is one franchise-wide shared theme')
check(theme_meta.get('background_images_packaged')==[], 'MHA theme manifest does not claim un-packaged background files')

# Enforce the deployment prompt limit across every exported bot card, not only named projects.
card_paths=sorted(ROOT.glob('Bots/**/Full bot .json exports/*.json'))
check(len(card_paths)==17, 'Expected seventeen deployed bot card exports', f'{len(card_paths)} found')
for card_path in card_paths:
    try:
        card=json.loads(card_path.read_text(encoding='utf-8-sig'))
        prompt=card.get('data',{}).get('system_prompt','')
        check(isinstance(prompt,str) and bool(prompt), f'Deployment prompt present: {card_path.name}')
        check(isinstance(prompt,str) and len(prompt)<=max_deployment_prompt_chars, f'Deployment prompt within the manifest effective-reading window: {card_path.name}', f'{len(prompt) if isinstance(prompt,str) else "non-string"} / {max_deployment_prompt_chars}')
        data=card.get('data',{})
        card_name=data.get('name','')
        prompt_sources={
            'Genshin Impact — RPG':'Bots/Genshin Impact/Behavior Prompts/GI.RPG Full Behavior Prompt.txt',
            'Genshin Impact — Story':'Bots/Genshin Impact/Behavior Prompts/GI.Story Full Behavior Prompt.txt',
            'Harry Potter 1991 — RPG':'Bots/Harry Potter/Behavior Prompts/HP.1991 RPG Full Behavior Prompt.txt',
            'Harry Potter 1991 — Story':'Bots/Harry Potter/Behavior Prompts/HP.1991 Story Full Behavior Prompt.txt',
            'Harry Potter Hybrid 1991 — RPG':'Bots/Harry Potter/Behavior Prompts/HP.Hybrid RPG Full Behavior Prompt.txt',
            'Harry Potter Hybrid 1991 — Story':'Bots/Harry Potter/Behavior Prompts/HP.Hybrid Story Full Behavior Prompt.txt',
            'Hogwarts Legacy 1890 — RPG':'Bots/Harry Potter/Behavior Prompts/HP.1890 RPG Full Behavior Prompt.txt',
            'Hogwarts Legacy 1890 — Story':'Bots/Harry Potter/Behavior Prompts/HP.1890 Story Full Behavior Prompt.txt',
            'Jujutsu Kaisen — RPG':'Bots/Jujutsu Kaisen/Behavior Prompts/JJK.RPG Full Behavior Prompt.txt',
            'Jujutsu Kaisen — Story':'Bots/Jujutsu Kaisen/Behavior Prompts/JJK.Story Full Behavior Prompt.txt',
            'My Hero Academia — RPG':'Bots/My Hero Academia/Behavior Prompts/MHA.RPG Full Behavior Prompt.txt',
            'My Hero Academia — Story':'Bots/My Hero Academia/Behavior Prompts/MHA.Story Full Behavior Prompt.txt',
            'Where Winds Meet — RPG':'Bots/Where Winds Meet/Behavior Prompts/WWM.RPG Bot Behavior Prompt.txt',
            'Marvel — Story':'Bots/Marvel/Behavior Prompts/Marvel.Story Full Behavior Prompt.txt',
            'Marvel — RPG':'Bots/Marvel/Behavior Prompts/Marvel.RPG Full Behavior Prompt.txt',
            'Dragon Ball — Story':'Bots/Dragon Ball/Behavior Prompts/DB.Story Full Behavior Prompt.txt',
            'Dragon Ball — RPG':'Bots/Dragon Ball/Behavior Prompts/DB.RPG Full Behavior Prompt.txt',
        }
        source_rel=prompt_sources.get(card_name,'')
        check(bool(source_rel), f'Deployment prompt source is mapped: {card_name or card_path.name}')
        if source_rel:
            source_path=ROOT/source_rel
            check(source_path.exists(), f'Deployment prompt source exists: {source_rel}')
            if source_path.exists() and isinstance(prompt,str):
                source_body=source_path.read_text(encoding='utf-8-sig')
                if card_name=='Where Winds Meet — RPG':
                    check(prompt.endswith(source_body), 'WWM card retains its complete bot-prompt source after the required-Lorebooks header')
                else:
                    check(prompt.startswith(source_body), f'{card_name} card retains its complete bot-prompt source before its card-specific addendum')
                check('x`x`' not in source_body and 'x`x`' not in prompt, f'{card_name} prompt has no stray editing marker')
        card_json_text=json.dumps(card,ensure_ascii=False)
        check(not re.search(r'PLAYER-ONLY HIGH-POWER START|PRIVATE USER-SIDE PROFILE',card_json_text,re.I), f'{card_name} card contains no private player-side starting profile')
    except Exception as ex:
        check(False, f'Deployment card parse: {card_path.name}', str(ex))

# WWM RPG Character Card V2: source attachment split, portability snapshot and field standards.
wwm_card_path=ROOT/'Bots/Where Winds Meet/Full bot .json exports/Where Winds Meet — RPG.json'
wwm_system_path=ROOT/'Bots/Where Winds Meet/Deployment Lorebooks/WWM.RPG System Lorebook.json'
wwm_universal_path=ROOT/'Bots/Where Winds Meet/Deployment Lorebooks/WWM.Universal Lorebook.json'
if wwm_card_path.exists():
    try:
        wwm_card=json.loads(wwm_card_path.read_text(encoding='utf-8-sig'))
        wwm_data=wwm_card.get('data',{})
        check(wwm_card.get('spec')=='chara_card_v2' and wwm_card.get('spec_version')=='2.0', 'Where Winds Meet RPG uses chara_card_v2')
        check(wwm_data.get('name')=='Where Winds Meet — RPG', 'Where Winds Meet RPG card name is correct')
        check(not any(k.lower() in {'avatar','image','image_url','portrait'} for k in wwm_data), 'Where Winds Meet RPG image remains unassigned in V2 import')
        wwm_greetings=wwm_data.get('alternate_greetings',[])
        check(len(wwm_greetings)==9, 'Where Winds Meet RPG has nine alternate greetings')
        check(all('{{char}}' not in str(x) for x in wwm_greetings), 'Where Winds Meet RPG greetings do not use char placeholder')
        check(all(len(str(x))>=1700 for x in wwm_greetings), 'Where Winds Meet RPG greetings meet expanded catalogue length baseline', str([len(str(x)) for x in wwm_greetings]))
        check(all(not re.search(r'^[A-Z][^\n]{0,50}:', str(g).rstrip().split('\n')[-1]) and not str(g).rstrip().endswith(('”','"')) for g in wwm_greetings), 'Where Winds Meet RPG greetings end in narration, not spoken dialogue')
        check(len(wwm_data.get('description',''))>=6000, 'Where Winds Meet RPG has a full-length Description', str(len(wwm_data.get('description',''))))
        check(len(wwm_data.get('personality',''))>=600, 'Where Winds Meet RPG has a developed Personality field', str(len(wwm_data.get('personality',''))))
        check(len(wwm_data.get('scenario',''))>=700, 'Where Winds Meet RPG has a developed Scenario field', str(len(wwm_data.get('scenario',''))))
        check(len(wwm_data.get('first_mes',''))>=1800 and wwm_data.get('first_mes','').rstrip().endswith('?'), 'Where Winds Meet RPG has a substantial answerable First Message', str(len(wwm_data.get('first_mes',''))))
        check(len(wwm_data.get('mes_example',''))>=1400 and wwm_data.get('mes_example','').rstrip().endswith('?'), 'Where Winds Meet RPG has expanded answerable Example Dialogue', str(len(wwm_data.get('mes_example',''))))
        wwm_notes=wwm_data.get('creator_notes','')
        check(len(wwm_notes)>=7000 and '<div' in wwm_notes and 'style=' in wwm_notes, 'Where Winds Meet RPG has substantial styled HTML Creator Notes', str(len(wwm_notes)))
        check(all(x in wwm_notes for x in ('Kimi K3','GLM 5.3','SoundCloud','Georgia')), 'Where Winds Meet RPG Creator Notes include runtime, soundtrack and visual direction')
        wwm_extensions=wwm_data.get('extensions',{})
        check('tags' not in wwm_data, 'Where Winds Meet RPG omits Studio bot-level tags from import JSON')
        check('description' not in wwm_data.get('character_book',{}), 'Where Winds Meet RPG omits Studio Lorebook summary from import JSON')
        check('goonpai' not in wwm_extensions, 'Where Winds Meet RPG omits GoonPAI-only Studio metadata from import JSON')
        wwm_book=wwm_data.get('character_book',{})
        wwm_entries=wwm_book.get('entries',[])
        check(len(wwm_entries)==435, 'Where Winds Meet RPG portability snapshot contains 435 entries', str(len(wwm_entries)))
        check(len({x.get('id') for x in wwm_entries})==len(wwm_entries), 'Where Winds Meet RPG portability entry IDs are unique')
        wwm_universal_marked=sum(1 for x in wwm_entries if x.get('extensions',{}).get('goonpai_book')=='WWM.Universal Lorebook')
        wwm_system_marked=sum(1 for x in wwm_entries if x.get('extensions',{}).get('goonpai_book')=='WWM.RPG System Lorebook')
        check(wwm_universal_marked==209 and wwm_system_marked==226, 'Where Winds Meet RPG portability snapshot preserves 209 Universal and 226 System source markers', f'{wwm_universal_marked} Universal / {wwm_system_marked} System')
        check('REQUIRED RPG MATERIALS' in wwm_data.get('system_prompt','') and '226-entry WWM RPG System Lorebook' in wwm_data.get('system_prompt','') and '209-entry WWM Universal Lorebook' in wwm_data.get('system_prompt',''), 'Where Winds Meet RPG prompt declares both separate required source books')
        check(not re.search(r'\b(?:MODEL|Model|Revision|Rev\.?)\s*#?\s*\d+\b', json.dumps(wwm_card,ensure_ascii=False)), 'Where Winds Meet RPG card has no internal Model/Revision labels')
        check('Nothing has been chosen for this opening' in str(wwm_greetings[-1]) if wwm_greetings else False, 'Where Winds Meet RPG AG9 is a genuinely open custom start')
    except Exception as ex:
        check(False, 'Where Winds Meet RPG Character Card V2 static validation', str(ex))
else:
    check(False, 'Where Winds Meet RPG Character Card V2 export exists')
if wwm_system_path.exists() and wwm_universal_path.exists():
    try:
        wwm_system_entries=json.loads(wwm_system_path.read_text(encoding='utf-8-sig'))
        wwm_universal_entries=json.loads(wwm_universal_path.read_text(encoding='utf-8-sig'))
        check(len(wwm_system_entries)==226, 'WWM RPG System source has 226 entries', str(len(wwm_system_entries)))
        check(len(wwm_universal_entries)==209, 'WWM Universal source has 209 entries', str(len(wwm_universal_entries)))
        check(not re.search(r'\b(?:MODEL|Model|Revision|Rev\.?)\s*#?\s*\d+\b', json.dumps(wwm_system_entries,ensure_ascii=False)), 'WWM RPG System source has no internal Model/Revision labels')
    except Exception as ex:
        check(False, 'WWM source Lorebook static validation', str(ex))
else:
    check(False, 'Both WWM source Lorebooks exist')

# Dragon Ball Story/RPG release architecture and Ki applicability checks.
db_universal_rel='Bots/Dragon Ball/Deployment Lorebooks/DB.Universal Lorebook.json'
db_system_rel='Bots/Dragon Ball/Deployment Lorebooks/DB.RPG System Lorebook.json'
db_universal_path=ROOT/db_universal_rel
db_system_path=ROOT/db_system_rel
if db_universal_path.exists() and db_system_path.exists():
    try:
        db_universal=json.loads(db_universal_path.read_text(encoding='utf-8-sig'))
        db_system=json.loads(db_system_path.read_text(encoding='utf-8-sig'))
        du_entries=db_universal.get('entries',[])
        ds_entries=db_system if isinstance(db_system,list) else db_system.get('entries',[])
        check(len(du_entries)==101, 'Dragon Ball Universal Lorebook has 101 factual entries', str(len(du_entries)))
        check(len(ds_entries)==148, 'Dragon Ball RPG System Lorebook has 148 mechanics entries', str(len(ds_entries)))
        check(len({x.get('id') for x in du_entries})==len(du_entries), 'Dragon Ball Universal entry IDs are unique')
        check(len({x.get('name') for x in du_entries})==len(du_entries), 'Dragon Ball Universal entry names are unique')
        check(all(x.get('enabled') is True and x.get('name','').startswith('DB.') and x.get('extensions',{}).get('goonpai_book')=='DB.Universal Lorebook' for x in du_entries), 'Dragon Ball Universal entries are enabled and correctly source-marked')
        check(len({x.get('id') for x in ds_entries})==len(ds_entries), 'Dragon Ball RPG System entry IDs are unique')
        check(len({x.get('name') for x in ds_entries})==len(ds_entries), 'Dragon Ball RPG System entry names are unique')
        check(all(x.get('enabled') is True and x.get('name','').startswith('DB.') and x.get('extensions',{}).get('goonpai_book')=='DB.RPG System Lorebook' for x in ds_entries), 'Dragon Ball RPG System entries are enabled and correctly source-marked')
        check(all(isinstance(x.get('key'),list) and x.get('key') and isinstance(x.get('tags'),list) and x.get('tags') for x in ds_entries), 'Dragon Ball RPG System entries have actual trigger arrays and tags')
        triggers=json.dumps([(x.get('key'),x.get('keysecondary'),x.get('tags')) for x in ds_entries],ensure_ascii=False)
        check(not re.search(r'Generic RPG|setting-independent|Generic-only',triggers,re.I), 'Dragon Ball RPG trigger metadata contains no generic/setting-independent residue')
        check('DRAGON BALL GLOBAL OVERRIDE' in next(x.get('content','') for x in ds_entries if x.get('name','').startswith('DB.001')), 'Dragon Ball RPG System has the global Ki/resource override')
        check('KI IS NOT MANA' in next(x.get('content','') for x in ds_entries if x.get('name','').startswith('DB.001')), 'Dragon Ball global override keeps Ki distinct from Mana')
        check(not re.search(r'PLAYER-ONLY HIGH-POWER START|PRIVATE USER-SIDE PROFILE',json.dumps(ds_entries,ensure_ascii=False),re.I), 'Dragon Ball public RPG System contains no private player profile')
        db_prompts={'Dragon Ball — Story':'Bots/Dragon Ball/Behavior Prompts/DB.Story Full Behavior Prompt.txt','Dragon Ball — RPG':'Bots/Dragon Ball/Behavior Prompts/DB.RPG Full Behavior Prompt.txt'}
        for db_name,prompt_rel in db_prompts.items():
            card_rel=f'Bots/Dragon Ball/Full bot .json exports/{db_name}.json'
            cp=ROOT/card_rel
            check(cp.exists(), f'{db_name} Character Card V2 export exists')
            if not cp.exists(): continue
            card=json.loads(cp.read_text(encoding='utf-8-sig'))
            data=card.get('data',{})
            check(card.get('spec')=='chara_card_v2' and card.get('spec_version')=='2.0', f'{db_name} is Character Card V2')
            check(data.get('name')==db_name, f'{db_name} card name matches')
            check(len(data.get('alternate_greetings',[]))==9 and all(len(str(g))>=1700 for g in data.get('alternate_greetings',[])), f'{db_name} has nine long-form alternate greetings')
            check(all('{{char}}' not in str(g) for g in data.get('alternate_greetings',[])) and '{{char}}' not in data.get('mes_example',''), f'{db_name} has no char placeholders in greetings/examples')
            check('tags' not in data and 'description' not in data.get('character_book',{}) and 'goonpai' not in data.get('extensions',{}), f'{db_name} omits Studio-only card fields')
            check(len(data.get('description',''))>=6000 and len(data.get('personality',''))>=600 and len(data.get('scenario',''))>=700 and len(data.get('first_mes',''))>=1800 and len(data.get('mes_example',''))>=1400, f'{db_name} card fields meet length baselines')
            check(len(data.get('creator_notes',''))>=7000 and all(x in data.get('creator_notes','') for x in ('Kimi K3','GLM 5.3','SoundCloud','Georgia')), f'{db_name} Creator Notes are full-length and contain runtime guidance')
            prompt_path=ROOT/prompt_rel
            check(prompt_path.exists(), f'{db_name} behaviour prompt source exists')
            if prompt_path.exists():
                source_prompt=prompt_path.read_text(encoding='utf-8-sig')
                check(data.get('system_prompt','').startswith(source_prompt), f'{db_name} card embeds its full behaviour prompt')
            card_text=json.dumps(card,ensure_ascii=False)
            check(not re.search(r'PLAYER-ONLY HIGH-POWER START|PRIVATE USER-SIDED PROFILE',card_text,re.I), f'{db_name} has no private player-profile leakage')
            entries=data.get('character_book',{}).get('entries',[])
            if db_name=='Dragon Ball — Story':
                check(len(entries)==101, 'Dragon Ball Story card embeds the 101-entry Universal Lorebook')
                check(all(x.get('extensions',{}).get('goonpai_book')=='DB.Universal Lorebook' for x in entries), 'Dragon Ball Story embeds only factual Universal entries')
                check('Apply DB.RPG System Lorebook' not in data.get('system_prompt','') and 'always-on RPG' not in data.get('system_prompt','').lower(), 'Dragon Ball Story prompt excludes RPG mechanics')
            else:
                check(len(entries)==249, 'Dragon Ball RPG card embeds 249 portability entries', str(len(entries)))
                counts={name:sum(1 for x in entries if x.get('extensions',{}).get('goonpai_book')==name) for name in ('DB.Universal Lorebook','DB.RPG System Lorebook')}
                check(counts=={'DB.Universal Lorebook':101,'DB.RPG System Lorebook':148}, 'Dragon Ball RPG snapshot contains 101 Universal + 148 System entries', str(counts))
                check('DB.RPG System Lorebook' in data.get('system_prompt','') and 'DB.Universal Lorebook' in data.get('system_prompt',''), 'Dragon Ball RPG prompt declares both source books')
                check('Power Resource is Not Applicable' in data.get('system_prompt',''), 'Dragon Ball RPG prompt defines non-Ki resource handling')
                check('[STATUS — STANDARD MODE]' in data.get('first_mes','') and all('[STATUS — STANDARD MODE]' in str(x) for x in data.get('alternate_greetings',[])), 'Dragon Ball RPG primary and alternate openings include their mandatory status footer')
        user_master=ROOT/'Bots/Dragon Ball/Behavior Prompts/DB.User-Sided RPG Master Behavior Prompt.txt'
        check(user_master.exists(), 'Dragon Ball private player-side master prompt exists')
        if user_master.exists():
            ut=user_master.read_text(encoding='utf-8-sig')
            check(len(ut)<=120000 and 'PLAYER-ONLY HIGH-POWER START' in ut, 'Dragon Ball private user-side profile remains separately stored and within storage limit')
    except Exception as ex:
        check(False, 'Dragon Ball Story/RPG static validation', str(ex))
else:
    check(False, 'Both Dragon Ball source Lorebooks exist')

# Marvel Story/RPG release architecture: factual and executable Lorebooks stay separate.
marvel_universal_rel='Bots/Marvel/Deployment Lorebooks/MAR.Universal Lorebook.json'
marvel_system_rel='Bots/Marvel/Deployment Lorebooks/MAR.RPG System Lorebook.json'
marvel_universal_path=ROOT/marvel_universal_rel
marvel_system_path=ROOT/marvel_system_rel
if marvel_universal_path.exists() and marvel_system_path.exists():
    try:
        marvel_universal=json.loads(marvel_universal_path.read_text(encoding='utf-8-sig'))
        marvel_system=json.loads(marvel_system_path.read_text(encoding='utf-8-sig'))
        mu_entries=marvel_universal.get('entries',[])
        ms_entries=marvel_system if isinstance(marvel_system,list) else marvel_system.get('entries',[])
        check(len(mu_entries)==77, 'Marvel Universal Lorebook has 77 factual entries', str(len(mu_entries)))
        check(len(ms_entries)==148, 'Marvel RPG System Lorebook has 148 executable entries', str(len(ms_entries)))
        check(len({x.get('id') for x in mu_entries})==len(mu_entries), 'Marvel Universal entry IDs are unique')
        check(len({x.get('name') for x in mu_entries})==len(mu_entries), 'Marvel Universal entry names are unique')
        check(all(x.get('name','').startswith('MAR.') and x.get('extensions',{}).get('goonpai_book')=='MAR.Universal Lorebook' for x in mu_entries), 'Marvel Universal entries carry MAR prefix and correct source-book marker')
        check(all(x.get('enabled') is True for x in mu_entries), 'Marvel Universal entries are all enabled')
        check(len({x.get('id') for x in ms_entries})==len(ms_entries), 'Marvel RPG System entry IDs are unique')
        check(len({x.get('name') for x in ms_entries})==len(ms_entries), 'Marvel RPG System entry names are unique')
        check(all(x.get('name','').startswith('MAR.') and x.get('extensions',{}).get('goonpai_book')=='MAR.RPG System Lorebook' for x in ms_entries), 'Marvel RPG System entries carry MAR prefix and correct source-book marker')
        check(all(x.get('enabled') is True for x in ms_entries), 'Marvel RPG System entries are all enabled')
        check(all(isinstance(x.get('key'),list) and x.get('key') and isinstance(x.get('tags'),list) and x.get('tags') for x in ms_entries), 'Marvel RPG System entries contain actual primary triggers and tags')
        trigger_text=json.dumps([(x.get('key'),x.get('keysecondary'),x.get('tags')) for x in ms_entries],ensure_ascii=False)
        check(not re.search(r'Generic RPG|setting-independent',trigger_text,re.I), 'Marvel RPG System trigger metadata contains no generic/setting-independent residue')
        check('MARVEL GLOBAL OVERRIDE' in next(x.get('content','') for x in ms_entries if x.get('name','').startswith('MAR.001')), 'Marvel RPG System applies the global source-specific Mana/resource override')
        check('characters without such a reserve have no Mana pool' in next(x.get('content','') for x in ms_entries if x.get('name','').startswith('MAR.001')), 'Marvel global resource override prevents universal Mana pools')
        check(not re.search(r'PLAYER-ONLY HIGH-POWER START|PRIVATE USER-SIDE PROFILE',json.dumps(marvel_system,ensure_ascii=False),re.I), 'Marvel public RPG System contains no private player starting package')
        marvel_prompt_paths={
            'Marvel — Story':'Bots/Marvel/Behavior Prompts/Marvel.Story Full Behavior Prompt.txt',
            'Marvel — RPG':'Bots/Marvel/Behavior Prompts/Marvel.RPG Full Behavior Prompt.txt',
        }
        for marvel_name, prompt_rel in marvel_prompt_paths.items():
            card_rel=f'Bots/Marvel/Full bot .json exports/{marvel_name}.json'
            card_path=ROOT/card_rel
            check(card_path.exists(), f'{marvel_name} Character Card V2 export exists')
            if not card_path.exists():
                continue
            card=json.loads(card_path.read_text(encoding='utf-8-sig'))
            data=card.get('data',{})
            check(card.get('spec')=='chara_card_v2' and card.get('spec_version')=='2.0', f'{marvel_name} uses Character Card V2')
            check(data.get('name')==marvel_name, f'{marvel_name} card name matches')
            check(len(data.get('alternate_greetings',[]))==9, f'{marvel_name} has exactly nine alternate greetings')
            check(all(len(str(g))>=1700 for g in data.get('alternate_greetings',[])), f'{marvel_name} alternate greetings meet the 1,700-character baseline')
            check(all('{{char}}' not in str(g) for g in data.get('alternate_greetings',[])) and '{{char}}' not in data.get('mes_example',''), f'{marvel_name} does not use char placeholders in greetings or examples')
            check(not any(k.lower() in {'avatar','image','image_url','portrait'} for k in data), f'{marvel_name} avatar remains unassigned in the import')
            check('tags' not in data and 'description' not in data.get('character_book',{}) and 'goonpai' not in data.get('extensions',{}), f'{marvel_name} omits Studio-only payload fields')
            check(len(data.get('description',''))>=6000 and len(data.get('personality',''))>=600 and len(data.get('scenario',''))>=700 and len(data.get('first_mes',''))>=1800 and len(data.get('mes_example',''))>=1400, f'{marvel_name} core V2 character fields meet catalogue length baselines')
            notes=data.get('creator_notes','')
            check(len(notes)>=7000 and all(x in notes for x in ('Kimi K3','GLM 5.3','SoundCloud','Georgia')), f'{marvel_name} Creator Notes are full-length and include runtime/presentation guidance')
            prompt=data.get('system_prompt','')
            check(len(prompt)<=28000, f'{marvel_name} deployment prompt fits the 28,000-character window')
            prompt_path=ROOT/prompt_rel
            check(prompt_path.exists(), f'{marvel_name} behaviour prompt source exists')
            if prompt_path.exists():
                prompt_source=prompt_path.read_text(encoding='utf-8-sig')
                check(prompt.startswith(prompt_source), f'{marvel_name} card embeds its complete behaviour prompt')
            card_text=json.dumps(card,ensure_ascii=False)
            check(not re.search(r'PLAYER-ONLY HIGH-POWER START|PRIVATE USER-SIDE PROFILE',card_text,re.I), f'{marvel_name} card contains no private player-side profile')
            entries=data.get('character_book',{}).get('entries',[])
            if marvel_name=='Marvel — Story':
                check(len(entries)==77, 'Marvel Story embeds only the 77-entry factual Universal Lorebook', str(len(entries)))
                check(all(x.get('extensions',{}).get('goonpai_book')=='MAR.Universal Lorebook' for x in entries), 'Marvel Story embedded entries are factual-source only')
                check('MAR.RPG System Lorebook' not in prompt, 'Marvel Story prompt excludes RPG mechanics')
                check(data.get('first_mes','').rstrip().endswith('?') and data.get('mes_example','').rstrip().endswith('?'), 'Marvel Story first message and example end with answerable prompts')
            else:
                check(len(entries)==225, 'Marvel RPG embeds 225 portability entries', str(len(entries)))
                check(len({x.get('id') for x in entries})==225, 'Marvel RPG portability snapshot entry IDs are unique')
                book_counts={name:sum(1 for x in entries if x.get('extensions',{}).get('goonpai_book')==name) for name in ('MAR.Universal Lorebook','MAR.RPG System Lorebook')}
                check(book_counts=={'MAR.Universal Lorebook':77,'MAR.RPG System Lorebook':148}, 'Marvel RPG portability snapshot retains 77 Universal + 148 System entries', str(book_counts))
                check('MAR.RPG System Lorebook' in prompt and 'MAR.Universal Lorebook' in prompt, 'Marvel RPG prompt declares both separate source Lorebooks')
                check('no universal marvel mana pool' in prompt.lower(), 'Marvel RPG prompt prevents a universal Mana assumption')
                check('Power Resource: Not Applicable' in prompt, 'Marvel RPG prompt defines non-Mana resource handling')
                check(data.get('first_mes','').find('[STATUS — STANDARD MODE]')>=0, 'Marvel RPG opening includes mandatory status footer')
            # Exact source/card entry parity uses the source-book marker and source entry name.
            universal_embedded=[x for x in entries if x.get('extensions',{}).get('goonpai_book')=='MAR.Universal Lorebook']
            system_embedded=[x for x in entries if x.get('extensions',{}).get('goonpai_book')=='MAR.RPG System Lorebook']
            source_u={x.get('name'):x for x in mu_entries}
            source_s={x.get('name'):x for x in ms_entries}
            card_u={x.get('name'):x for x in universal_embedded}
            card_s={x.get('name'):x for x in system_embedded}
            check(set(card_u)==set(source_u), f'{marvel_name} embedded Universal entry names match source')
            check(set(card_s)==(set(source_s) if marvel_name=='Marvel — RPG' else set()), f'{marvel_name} embedded System entry names match source architecture')
            for n, source_entry in source_u.items():
                target=card_u.get(n)
                if target:
                    check(target.get('content')==source_entry.get('content') and target.get('keys')==source_entry.get('keys'), f'{marvel_name} Universal source parity: {n}')
            for n, source_entry in source_s.items():
                target=card_s.get(n)
                if target:
                    check(target.get('content')==source_entry.get('content') and target.get('key')==source_entry.get('key') and target.get('tags')==source_entry.get('tags'), f'{marvel_name} RPG System source parity: {n}')
        user_master_path=ROOT/'Bots/Marvel/Behavior Prompts/Marvel.User-Sided RPG Master Behavior Prompt.txt'
        check(user_master_path.exists(), 'Marvel private player-side master prompt exists')
        if user_master_path.exists():
            user_master_text=user_master_path.read_text(encoding='utf-8-sig')
            check(len(user_master_text)<=120000, 'Marvel user-sided master is within the reported 120,000-character storage limit', str(len(user_master_text)))
            check('PLAYER-ONLY HIGH-POWER START' in user_master_text and 'Total Level 20' in user_master_text, 'Marvel private user-side profile remains in its separate master only')
        notes_path=ROOT/'Bot Setup/Creator Notes/Marvel RPG.html'
        notes_text=notes_path.read_text(encoding='utf-8-sig') if notes_path.exists() else ''
        rpg_card=json.loads((ROOT/'Bots/Marvel/Full bot .json exports/Marvel — RPG.json').read_text(encoding='utf-8-sig')) if (ROOT/'Bots/Marvel/Full bot .json exports/Marvel — RPG.json').exists() else {}
        check(bool(notes_text) and notes_text==rpg_card.get('data',{}).get('creator_notes',''), 'Marvel RPG Creator Notes standalone HTML exactly matches its card field')
    except Exception as ex:
        check(False, 'Marvel Story/RPG static validation', str(ex))
else:
    check(False, 'Both Marvel source Lorebooks exist')

# Where Winds Meet shared chat theme — standalone presentation asset.
wwm_theme_rel=manifest_data.get('chat_themes',{}).get('themes',{}).get('where_winds_meet',{}).get('css_path','')
if wwm_theme_rel:
    wwm_theme_path=ROOT/wwm_theme_rel
    if wwm_theme_path.exists():
        wwm_css=wwm_theme_path.read_text(encoding='utf-8')
        check(len(wwm_css)<20000, 'WWM chat theme stays below the 20,000-character limit', str(len(wwm_css)))
        check(':root {' in wwm_css and '[data-theme="light"] {' in wwm_css, 'WWM chat theme defines dark and light palettes')
        check(not re.search(r'url\s*\(|@import|@font-face|@media',wwm_css,re.I), 'WWM chat theme contains no URL or prohibited external/unsupported CSS directives')
        wwm_setup_rel=manifest_data.get('studio_setup_packs',{}).get('WWM_RPG','')
        wwm_setup_text=(ROOT/wwm_setup_rel).read_text(encoding='utf-8') if wwm_setup_rel and (ROOT/wwm_setup_rel).exists() else ''
        check(wwm_theme_rel in wwm_setup_text, 'WWM Studio setup pack identifies the shared chat stylesheet')
    else:
        check(False, 'WWM shared chat stylesheet exists', wwm_theme_rel)
else:
    check(False, 'WWM shared chat stylesheet is registered in the project manifest')

# Harry Potter has one shared franchise stylesheet across its six deployed bots.
hp_theme_rel=manifest_data.get('chat_themes',{}).get('themes',{}).get('harry_potter',{}).get('css_path','')
if hp_theme_rel:
    hp_theme_path=ROOT/hp_theme_rel
    if hp_theme_path.exists():
        hp_css=hp_theme_path.read_text(encoding='utf-8')
        check(len(hp_css)<20000, 'HP shared chat theme stays below the 20,000-character limit', str(len(hp_css)))
        check(':root {' in hp_css and '[data-theme="light"] {' in hp_css, 'HP shared chat theme defines dark and light palettes')
        check(not re.search(r'url\s*\(|@import|@font-face|@media',hp_css,re.I), 'HP shared chat theme contains no URL or prohibited external/unsupported CSS directives')
        hp_setup_paths=[
            'Bot Setup/Harry_Potter_1991_-_Story Studio Setup.md',
            'Bot Setup/Harry_Potter_1991_-_RPG Studio Setup.md',
            'Bot Setup/Hogwarts_Legacy_1890_-_Story Studio Setup.md',
            'Bot Setup/Hogwarts_Legacy_1890_-_RPG Studio Setup.md',
            'Bot Setup/Harry_Potter_Hybrid_1991_-_Story Studio Setup.md',
            'Bot Setup/Harry_Potter_Hybrid_1991_-_RPG Studio Setup.md',
        ]
        for hp_setup_rel in hp_setup_paths:
            hp_setup_path=ROOT/hp_setup_rel
            hp_setup_text=hp_setup_path.read_text(encoding='utf-8') if hp_setup_path.exists() else ''
            check(hp_theme_rel in hp_setup_text, f'HP setup pack references the single shared theme: {hp_setup_path.name}')
    else:
        check(False, 'HP shared franchise chat stylesheet exists', hp_theme_rel)
else:
    check(False, 'HP shared franchise chat stylesheet is registered in the project manifest')

# Shared franchise chat-theme integrity: one stylesheet per deployed franchise.
def _theme_contrast_ratio(foreground, background):
    def _relative_luminance(value):
        channels=[int(value[i:i+2],16)/255 for i in (1,3,5)]
        channels=[v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4 for v in channels]
        return 0.2126*channels[0]+0.7152*channels[1]+0.0722*channels[2]
    first=_relative_luminance(foreground)
    second=_relative_luminance(background)
    return (max(first,second)+0.05)/(min(first,second)+0.05)

theme_specs=[
    ('genshin_impact','Bots/Genshin Impact/Chat Theme/GI.Chat Theme.css',['Genshin_Story','Genshin_RPG']),
    ('harry_potter','Bots/Harry Potter/Chat Theme/HP.Chat Theme.css',['HP_1991_Story','HP_1991_RPG','HP_1890_Story','HP_1890_RPG','HP_Hybrid_Story','HP_Hybrid_RPG']),
    ('jujutsu_kaisen','Bots/Jujutsu Kaisen/Chat Theme/JJK.Chat Theme.css',['JJK_Story','JJK_RPG']),
    ('my_hero_academia','Bots/My Hero Academia/Chat Theme/MHA.Chat Theme.css',['MHA_Story','MHA_RPG']),
    ('where_winds_meet','Bots/Where Winds Meet/Chat Theme/WWM.Chat Theme.css',['WWM_RPG']),
    ('marvel','Bots/Marvel/Chat Theme/MAR.Chat Theme.css',['Marvel_Story','Marvel_RPG']),
    ('dragon_ball','Bots/Dragon Ball/Chat Theme/DB.Chat Theme.css',['Dragon_Ball_Story','Dragon_Ball_RPG']),
]
theme_variable_names={
    '--color-page','--color-surface','--color-raised','--color-line','--color-ink','--color-muted',
    '--color-accent','--color-accent-ink','--color-accent-soft','--color-mint','--color-warn',
    '--radius-panel','--radius-control','--font-display','--font-body','--font-mono',
    '--rp-speech','--rp-action','--rp-thought'
}
theme_allowed_props=set('color background background-color background-image background-position background-size background-repeat background-clip -webkit-background-clip -webkit-text-fill-color border border-color border-width border-style border-radius border-top border-right border-bottom border-left border-top-color border-right-color border-bottom-color border-left-color outline outline-color outline-width outline-style outline-offset box-shadow text-shadow font-family font-size font-weight font-style font-variant letter-spacing line-height text-transform text-decoration text-decoration-color text-decoration-line text-decoration-style text-decoration-thickness text-underline-offset opacity accent-color caret-color color-scheme filter backdrop-filter transform animation transition'.split())
theme_allowed_classes={'btn','btn-primary','btn-quiet','field','chip','chip-on','toggle','check','range','headline','label-mono','rp-text','rp-speech','rp-action','rp-thought','rp-quote','rp-heading','turn-root','turn-name','bubble','gp-sidebar','gp-topbar','gp-tabbar','gp-main','gp-card','gp-chat-header','composer'}
for theme_key,theme_rel,pack_keys in theme_specs:
    theme_meta=manifest_data.get('chat_themes',{}).get('themes',{}).get(theme_key,{})
    theme_path=ROOT/theme_rel
    check(theme_path.exists(), f'{theme_key} shared chat stylesheet exists', theme_rel)
    check(theme_meta.get('css_path')==theme_rel, f'{theme_key} theme path agrees with manifest metadata')
    if theme_path.exists():
        css=theme_path.read_text(encoding='utf-8-sig')
        check(len(css)<20000, f'{theme_key} CSS stays below 20,000 characters', str(len(css)))
        check(css.count('{')==css.count('}'), f'{theme_key} CSS braces are balanced')
        check(':root {' in css and '[data-theme="light"]' in css, f'{theme_key} CSS has dark and light palettes')
        for scheme_name, token_pattern in (
            ('dark',r':root\s*\{([^}]*)\}'),
            ('light',r'\[data-theme="light"\]\s*\{([^}]*)\}'),
        ):
            token_match=re.search(token_pattern,css,re.S)
            token_text=token_match.group(1) if token_match else ''
            color_tokens={name.lower():value for name,value in re.findall(r'--([a-z-]+)\s*:\s*(#[0-9a-f]{6})',token_text,re.I)}
            required_tokens={'color-page','color-surface','color-raised','color-ink','color-muted','color-accent','color-accent-ink'}
            heading_token=theme_meta.get('heading_text_token','color-accent')
            required_tokens.add(heading_token)
            complete_tokens=required_tokens.issubset(color_tokens)
            check(complete_tokens, f'{theme_key} {scheme_name} palette defines contrast-test color tokens')
            if complete_tokens:
                normal_text_ratios=[
                    _theme_contrast_ratio(color_tokens['color-ink'],color_tokens['color-page']),
                    _theme_contrast_ratio(color_tokens['color-ink'],color_tokens['color-surface']),
                    _theme_contrast_ratio(color_tokens['color-muted'],color_tokens['color-page']),
                    _theme_contrast_ratio(color_tokens['color-muted'],color_tokens['color-surface']),
                    _theme_contrast_ratio(color_tokens['color-accent-ink'],color_tokens['color-accent']),
                ]
                heading_ratios=[
                    _theme_contrast_ratio(color_tokens[heading_token],color_tokens['color-page']),
                    _theme_contrast_ratio(color_tokens[heading_token],color_tokens['color-surface']),
                    _theme_contrast_ratio(color_tokens[heading_token],color_tokens['color-raised']),
                ]
                check(min(normal_text_ratios)>=4.5, f'{theme_key} {scheme_name} normal text contrast is at least 4.5:1', f'minimum {min(normal_text_ratios):.2f}:1')
                check(min(heading_ratios)>=3.0, f'{theme_key} {scheme_name} large heading contrast is at least 3:1', f'minimum {min(heading_ratios):.2f}:1')
        check(not re.search(r'url\s*\(|@import|@font-face|@media|@supports|@document',css,re.I), f'{theme_key} CSS has no external URLs or prohibited at-rules')
        selector_ok=True
        property_ok=True
        rule_blocks=re.findall(r'([^{}]+)\{([^{}]*)\}',css)
        check(bool(rule_blocks), f'{theme_key} CSS contains parseable flat rules')
        for raw_selector, declaration_block in rule_blocks:
            raw_selector=re.sub(r'/\*.*?\*/','',raw_selector,flags=re.S)
            for item in raw_selector.strip().split(','):
                item=item.strip()
                if item in {':root','[data-theme="light"]'}:
                    continue
                parsed=re.fullmatch(r'(\.[a-z-]+)(?:\s+(\.[a-z-]+))?(?::(?:hover|focus-within|focus-visible))?(?:::(?:placeholder|selection|before|after))?',item)
                if not parsed or any(group[1:] not in theme_allowed_classes for group in parsed.groups() if group):
                    selector_ok=False
            for raw_declaration in declaration_block.split(';'):
                declaration=raw_declaration.strip()
                if not declaration:
                    continue
                prop, separator, value=declaration.partition(':')
                if not separator or (prop.strip() not in theme_allowed_props and prop.strip() not in theme_variable_names):
                    property_ok=False
        check(selector_ok, f'{theme_key} CSS selectors use the allowed component classes')
        check(property_ok, f'{theme_key} CSS declarations use the allowed properties and variables')
    for pack_key in pack_keys:
        setup_rel=manifest_data.get('studio_setup_packs',{}).get(pack_key,'')
        setup_path=ROOT/setup_rel if setup_rel else ROOT/'__missing_setup_pack__'
        setup_text=setup_path.read_text(encoding='utf-8-sig') if setup_path.exists() else ''
        check(bool(setup_rel) and setup_path.exists(), f'{theme_key} Studio setup pack exists: {pack_key}')
        check(theme_rel in setup_text, f'{pack_key} references its single shared franchise theme')

# Theme backgrounds are source references only unless a redistribution licence is recorded.
for image_franchise in ('My Hero Academia', 'Jujutsu Kaisen'):
    image_dir=ROOT/'Bots'/image_franchise/'Chat Theme'/'Images'
    image_files=list(image_dir.glob('*')) if image_dir.exists() else []
    check(not image_files, f'{image_franchise} theme folder contains no unlicensed packaged wallpaper binaries', ', '.join(p.name for p in image_files))
# Harry Potter RPG campaigns use distinct mechanics loads: safe 1991 versus full 1890/Hybrid.
hp_1991_system_path=ROOT/'Bots/Harry Potter/Deployment Lorebooks/HP.1991 RPG System Lorebook.json'
if hp_1991_system_path.exists():
    safe_entries=json.loads(hp_1991_system_path.read_text(encoding='utf-8-sig'))
    safe_text=json.dumps(safe_entries,ensure_ascii=False)
    check(len(safe_entries)==160, 'HP 1991-safe RPG System Lorebook has 160 entries', str(len(safe_entries)))
    check(not re.search(r'ancient magic|ancient mana',safe_text,re.I), 'HP 1991-safe RPG System contains zero Ancient Magic/Mana references')
    check(not re.search(r'\bAM\s+attunement\b',safe_text,re.I), 'HP 1991-safe RPG System contains no Ancient Magic attunement shorthand')
    check(len({x.get('id') for x in safe_entries})==len(safe_entries), 'HP 1991-safe RPG System IDs are unique')
    check(all(x.get('extensions',{}).get('goonpai_book')=='HP.1991 RPG System Lorebook' for x in safe_entries), 'HP 1991-safe RPG System entries carry the correct source-book marker')
else:
    check(False, 'HP 1991-safe RPG System Lorebook exists')
split_manifest_path=ROOT/'Bots/Harry Potter/Deployment Lorebooks/Lorebook Split Manifest.json'
if split_manifest_path.exists():
    split=json.loads(split_manifest_path.read_text(encoding='utf-8-sig'))
    full_system=split.get('shared_mechanics_lorebook',{})
    safe_system=split.get('non_hybrid_1991_mechanics_lorebook',{})
    check(int(full_system.get('entries',-1))==185, 'HP shared RPG System split manifest records 185 entries')
    check(set(full_system.get('attached_to',[]))=={'1890 RPG','Hybrid RPG'}, 'HP shared RPG System is attached only to 1890 and Hybrid')
    check(safe_system.get('path','').endswith('HP.1991 RPG System Lorebook.json') and int(safe_system.get('entries',-1))==160, 'HP 1991-safe System source is separately recorded')
    check(set(safe_system.get('attached_to',[]))=={'1991 RPG'}, 'HP safe System is attached only to 1991')
hp_cards=sorted((ROOT/'Bots/Harry Potter/Full bot .json exports').glob('*RPG.json'))
for card_path in hp_cards:
    card=json.loads(card_path.read_text(encoding='utf-8-sig'))
    data=card.get('data',{})
    prompt=data.get('system_prompt','')
    if 'Harry Potter 1991 — RPG' == data.get('name'):
        check('selected 1991-safe HP RPG System Lorebook' in prompt, 'HP 1991 prompt identifies its period-safe System Lorebook')
        check(not re.search(r'ancient magic|ancient mana',json.dumps(data,ensure_ascii=False),re.I), 'HP 1991 RPG card contains zero Ancient Magic/Mana references')
        check(not re.search(r'ancient magic|ancient mana|hogwarts legacy|hybrid timeline',json.dumps(data,ensure_ascii=False),re.I), 'HP 1991 RPG card contains no special-system or cross-era references')
        check(not re.search(r'\bAM\s+attunement\b',json.dumps(data,ensure_ascii=False),re.I), 'HP 1991 RPG card contains no Ancient Magic attunement shorthand')
    else:
        check('Ancient Magic Ability' in prompt and 'complete Ancient Magic' in prompt, f'{card_path.name} retains its setting-eligible special-system guidance')
        check('24d' in prompt or 'ability–mastery interaction' in prompt.lower(), f'{card_path.name} recognises the full System interaction matrix')

# User-sided source masters are not presumed to be paste-ready deployment prompts.
user_side_audit=manifest_data.get('user_side_master_prompt_audit',{})
check(int(user_side_audit.get('storage_limit_characters',-1))==120000, 'User-side storage limit recorded as 120,000 characters')
check(user_side_audit.get('user_side_effective_reading_window_characters') is None, 'Unverified user-side effective reading window is not guessed')
for user_master in user_side_audit.get('source_masters',[]):
    user_master_path=ROOT/user_master.get('path','')
    if user_master_path.exists():
        user_master_text=user_master_path.read_text(encoding='utf-8-sig')
        check(len(user_master_text)==int(user_master.get('characters',-1)), f"User-side source master character count: {user_master.get('setting')}", f"{len(user_master_text)} / {user_master.get('characters')}")
        if len(user_master_text)>120000:
            check(not user_master.get('storage_fit',False) and 'source/reference master only' in user_master.get('status',''), f"Oversized {user_master.get('setting')} master is not marked paste-ready")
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
        if p.exists():
            raw=p.read_bytes()
            blob_sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()
            check(int(item.get('size_bytes',-1))==len(raw), f'Manifest byte size: {item["path"]}', f'{len(raw)} / {item.get("size_bytes")}')
            check(item.get('git_blob_sha')==blob_sha, f'Manifest Git blob SHA: {item["path"]}')
    check(int(m.get('files_inventory_count',-1))==len(m.get('files',[])), 'Manifest inventory count matches its file list')
    def validate_lorebook_meta(label, record):
        if not isinstance(record, dict) or not record.get('path'):
            return
        lore_path=ROOT/record['path']
        check(lore_path.exists(), f'{label} Lorebook path exists', record['path'])
        if not lore_path.exists():
            return
        raw=lore_path.read_bytes()
        if 'size_bytes' in record:
            check(len(raw)==int(record['size_bytes']), f'{label} Lorebook byte size', f'{len(raw)} / {record.get("size_bytes")}')
        if record.get('sha256'):
            check(sha(lore_path)==record['sha256'], f'{label} Lorebook SHA-256', f'{sha(lore_path)} / {record.get("sha256")}')
        if 'entries' in record:
            try:
                payload=json.loads(raw.decode('utf-8-sig'))
                actual_entries=len(payload) if isinstance(payload,list) else len(payload.get('entries',[]))
                check(actual_entries==int(record['entries']), f'{label} Lorebook entry count', f'{actual_entries} / {record.get("entries")}')
            except Exception as ex:
                check(False, f'{label} Lorebook entry count parse', str(ex))

    # Primary setting/system Lorebook summaries.
    for setting_key, setting_record in m.get('system_lorebooks',{}).items():
        validate_lorebook_meta(f'{setting_key} system', setting_record)
    wwm_meta=m.get('system_lorebooks',{}).get('where_winds_meet',{})
    if wwm_meta.get('universal_path'):
        validate_lorebook_meta('Where Winds Meet Universal', {
            'path':wwm_meta.get('universal_path'),
            'entries':wwm_meta.get('universal_entries'),
            'size_bytes':wwm_meta.get('universal_size_bytes'),
        })

    # Genshin 7.2 Universal source/card parity, including the deliberately unassigned GI.259 gap.
    gi_meta=m.get('gi_setting_lorebooks',{})
    gi_source_path=gi_meta.get('setting_reference',{}).get('path')
    gi_universal_path=ROOT/gi_source_path if gi_source_path else None
    if gi_universal_path and gi_universal_path.exists():
        gi_universal=json.loads(gi_universal_path.read_text(encoding='utf-8-sig'))
        gi_entries=gi_universal.get('entries',[])
        gi_names=[entry.get('name','') for entry in gi_entries]
        check(len(gi_entries)==261, 'GI Universal source contains 261 entries', str(len(gi_entries)))
        check('GI.261 | Starsealed Edict — Event-Exclusive Catalyst' in gi_names, 'GI Universal includes the Version 7.2 Starsealed Edict entry')
        check('GI.262 | Version 7.2 World Quest and Meeting Point Unlocks' in gi_names, 'GI Universal includes exact Version 7.2 quest/Meeting Point unlocks')
        check(not any(name.startswith('GI.259 |') for name in gi_names), 'GI.259 remains an unassigned identifier gap')
        gi_audit=m.get('gi_freshness_audit',{})
        check(gi_audit.get('id_integrity',{}).get('missing_ids')==['GI.259'], 'GI manifest explicitly records the unassigned GI.259 gap')
        for bot_key in ('Genshin_Story','Genshin_RPG'):
            bot_meta=m.get('gi_bot_exports',{}).get('bots',{}).get(bot_key,{})
            card_path=ROOT/bot_meta.get('path','')
            check(card_path.exists(), f'{bot_key} card exists for Universal parity check')
            if card_path.exists():
                card=json.loads(card_path.read_text(encoding='utf-8-sig')).get('data',{})
                card_entries=card.get('character_book',{}).get('entries',[])
                universal_entries=[entry for entry in card_entries if entry.get('extensions',{}).get('goonpai_book')=='GI.Universal Lorebook']
                source_by_name={entry.get('name'):entry for entry in gi_entries}
                check(len(universal_entries)==261, f'{bot_key} embeds all 261 GI Universal entries', str(len(universal_entries)))
                card_by_name={entry.get('name'):entry for entry in universal_entries}
                check(set(card_by_name)==set(source_by_name), f'{bot_key} GI Universal entry names match source')
                for gi_name, source_entry in source_by_name.items():
                    card_entry=card_by_name.get(gi_name)
                    if card_entry:
                        check(card_entry.get('content')==source_entry.get('content') and card_entry.get('keys')==source_entry.get('keys'), f'{bot_key} Universal content/keys parity: {gi_name}')
    else:
        check(False, 'GI Universal source exists for 7.2 freshness validation')

    # Integrated factual setting books and the RPG System books they attach beside.
    for setting_key in ('gi_setting_lorebooks','jjk_setting_lorebooks','mha_setting_lorebooks'):
        setting_record=m.get(setting_key,{})
        validate_lorebook_meta(f'{setting_key} factual setting', setting_record.get('setting_reference',{}))
        validate_lorebook_meta(f'{setting_key} RPG mechanics', setting_record.get('shared_mechanics_lorebook',{}))

    # Harry Potter branched/standalone architecture summaries.
    hp_meta=m.get('hp_setting_lorebooks',{})
    for group_name in ('branched_lorebooks','standalone_masters'):
        for lore_name, lore_record in hp_meta.get(group_name,{}).items():
            validate_lorebook_meta(f'HP {group_name}/{lore_name}', lore_record)
    validate_lorebook_meta('HP shared RPG mechanics', hp_meta.get('shared_mechanics_lorebook',{}))
    hp_1991_variant=hp_meta.get('non_hybrid_1991_rpg_variant',{})
    validate_lorebook_meta('HP non-hybrid 1991 RPG mechanics', {
        'path':hp_1991_variant.get('system_lorebook_path'),
        'entries':hp_1991_variant.get('system_lorebook_entries'),
        'sha256':hp_meta.get('file_sha256',{}).get('HP.1991 RPG System Lorebook.json'),
    })
    hp_1991_standalone=hp_meta.get('non_hybrid_1991_standalone_master',{})
    validate_lorebook_meta('HP non-hybrid 1991 standalone setting master', {
        'path':hp_1991_standalone.get('path'),
        'entries':hp_1991_standalone.get('entries'),
        'sha256':hp_meta.get('file_sha256',{}).get('HP.Original Timeline (1991) Standalone Master Lorebook.json'),
    })
    for basename, expected_hash in hp_meta.get('file_sha256',{}).items():
        matches=[item for item in m.get('files',[]) if item.get('path','').endswith('/'+basename)]
        check(len(matches)==1, f'HP SHA-256 filename resolves uniquely: {basename}', f'{len(matches)} matches')
        if len(matches)==1:
            source_path=ROOT/matches[0]['path']
            if source_path.exists():
                check(sha(source_path)==expected_hash, f'HP Lorebook SHA-256: {basename}', f'{sha(source_path)} / {expected_hash}')

    # Dandy's World factual Story and RPG System books remain separate source assets.
    dw_meta=m.get('dandys_world_source_audit',{})
    validate_lorebook_meta("Dandy's World RPG mechanics", {
        'path':dw_meta.get('system_lorebook_path'),
        'entries':dw_meta.get('system_lorebook_entries'),
        'size_bytes':dw_meta.get('system_lorebook_size_bytes'),
        'sha256':dw_meta.get('system_lorebook_sha256'),
    })
    validate_lorebook_meta("Dandy's World factual Story", {
        'path':dw_meta.get('story_lorebook_path'),
        'entries':dw_meta.get('story_lorebook_entries'),
        'size_bytes':dw_meta.get('story_lorebook_size_bytes'),
        'sha256':dw_meta.get('story_lorebook_sha256'),
    })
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
)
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
# Dandy's World is maintained as source-only factual and mechanics Lorebooks.
dw_meta=manifest_data.get('system_lorebooks', {}).get('dandys_world', {})
dw_sys_rel=dw_meta.get('path', "Bots/Dandy's World/Deployment Lorebooks/DW.RPG System Lorebook.json")
dw_story_rel=manifest_data.get('dandys_world_source_audit', {}).get('story_lorebook_path', "Bots/Dandy's World/DW.Dandys World Story Lorebook.json")
dw_sys_path=ROOT/dw_sys_rel
dw_story_path=ROOT/dw_story_rel
if dw_sys_path.exists():
    dw_system=json.loads(dw_sys_path.read_text(encoding='utf-8-sig'))
    check(len(dw_system.get('entries',[]))==int(dw_meta.get('entries',-1)), 'Dandy RPG System Lorebook entry count matches manifest')
    dw_text='\n'.join(e.get('content','') for e in dw_system.get('entries',[]))
    check('1 December 2026 at 01:58 UTC' in dw_text and 'no public patch notes' in dw_text, 'Dandy RPG System records the unclassified 1 December build without inferring mechanics')
else:
    check(False, 'Dandy RPG System Lorebook exists')
if dw_story_path.exists():
    dw_story=json.loads(dw_story_path.read_text(encoding='utf-8-sig'))
    check(len(dw_story)==int(manifest_data.get('dandys_world_source_audit',{}).get('story_lorebook_entries',-1)), 'Dandy Story Lorebook entry count matches manifest')
    dw_patch=next((e for e in dw_story if e.get('name','').startswith('DW.157 |')), {})
    check('1 December 2026 at 01:58 UTC' in dw_patch.get('content','') and 'no public patch notes' in dw_patch.get('content',''), 'Dandy Story patch-history entry records the unclassified 1 December build')
else:
    check(False, 'Dandy Story Lorebook exists')
# Non-hybrid 1991 HP configuration must not mention special systems or other campaign eras.
hp_1991_system_text=json.dumps(safe_entries,ensure_ascii=False)
check(not re.search(r'ancient magic|ancient mana|hogwarts legacy|hybrid timeline',hp_1991_system_text,re.I), 'HP 1991-safe System has no special-system or cross-era references')
hp_1991_rpg_prompt=ROOT/'Bots/Harry Potter/Behavior Prompts/HP.1991 RPG Full Behavior Prompt.txt'
if hp_1991_rpg_prompt.exists():
    check(not re.search(r'ancient magic|ancient mana|hogwarts legacy|hybrid timeline',hp_1991_rpg_prompt.read_text(encoding='utf-8'),re.I), 'HP 1991 RPG behavior prompt has no special-system or cross-era references')
hp_1991_story_prompt=ROOT/'Bots/Harry Potter/Behavior Prompts/HP.1991 Story Full Behavior Prompt.txt'
if hp_1991_story_prompt.exists():
    check(not re.search(r'ancient magic|ancient mana|hogwarts legacy|hybrid timeline',hp_1991_story_prompt.read_text(encoding='utf-8'),re.I), 'HP 1991 Story behavior prompt has no special-system or cross-era references')
for hp_1991_setup_rel in (
    'Bot Setup/Harry_Potter_1991_-_RPG Studio Setup.md',
    'Bot Setup/Harry_Potter_1991_-_Story Studio Setup.md',
):
    hp_1991_setup_path=ROOT/hp_1991_setup_rel
    if hp_1991_setup_path.exists():
        check(not re.search(r'ancient magic|ancient mana|hogwarts legacy|hybrid timeline',hp_1991_setup_path.read_text(encoding='utf-8'),re.I), f'HP 1991 Studio setup has no special-system or cross-era references: {hp_1991_setup_path.name}')
# The 1991 standalone HP setting master is self-contained and contains no cross-setting special-system references.
hp_1991_standalone_rel='Bots/Harry Potter/Standalone Master Lorebooks/HP.Original Timeline (1991) Standalone Master Lorebook.json'
hp_1991_standalone_path=ROOT/hp_1991_standalone_rel
if hp_1991_standalone_path.exists():
    hp_1991_standalone=json.loads(hp_1991_standalone_path.read_text(encoding='utf-8-sig'))
    check(len(hp_1991_standalone)==473, 'HP 1991 standalone master retains 473 entries', str(len(hp_1991_standalone)))
    hp_1991_standalone_text=json.dumps(hp_1991_standalone,ensure_ascii=False)
    check(not re.search(r'ancient magic|ancient mana|hogwarts legacy|hybrid timeline',hp_1991_standalone_text,re.I), 'HP 1991 standalone master contains no special-system or cross-setting references')
else:
    check(False, 'HP 1991 standalone master exists')

# Shared factual references used by non-hybrid 1991 must also remain period-safe.
for hp_1991_fact_rel, hp_1991_fact_label in (
    ('Bots/Harry Potter/Deployment Lorebooks/HP.Original Timeline (1991) Lorebook.json', 'HP 1991 factual timeline Lorebook'),
    ('Bots/Harry Potter/Deployment Lorebooks/HP.Universal Lorebook.json', 'HP shared Universal Lorebook'),
    ('Bots/Harry Potter/Full bot .json exports/Harry Potter 1991 — Story.json', 'HP 1991 Story card'),
):
    hp_1991_fact_path=ROOT/hp_1991_fact_rel
    if hp_1991_fact_path.exists():
        hp_1991_fact_data=json.loads(hp_1991_fact_path.read_text(encoding='utf-8-sig'))
        check(not re.search(r'ancient magic|ancient mana|hogwarts legacy|hybrid timeline',json.dumps(hp_1991_fact_data,ensure_ascii=False),re.I), f'{hp_1991_fact_label} contains no special-system or cross-era references')
    else:
        check(False, f'{hp_1991_fact_label} exists')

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
        check(len(data.get('system_prompt',''))<=max_deployment_prompt_chars, f'{expected_name} system_prompt is within the 28,000-character effective-reading window', f"{len(data.get('system_prompt',''))} / {max_deployment_prompt_chars}")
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


# All seventeen bots have independent, manually applied Studio setup packs.
setup_packs=manifest_data.get('studio_setup_packs',{})
expected_setup_bots=[
    ('Genshin_Story','Genshin Impact — Story',False),
    ('Genshin_RPG','Genshin Impact — RPG',True),
    ('HP_1991_Story','Harry Potter 1991 — Story',False),
    ('HP_1991_RPG','Harry Potter 1991 — RPG',True),
    ('HP_1890_Story','Hogwarts Legacy 1890 — Story',False),
    ('HP_1890_RPG','Hogwarts Legacy 1890 — RPG',True),
    ('HP_Hybrid_Story','Harry Potter Hybrid 1991 — Story',False),
    ('HP_Hybrid_RPG','Harry Potter Hybrid 1991 — RPG',True),
    ('JJK_Story','Jujutsu Kaisen — Story',False),
    ('JJK_RPG','Jujutsu Kaisen — RPG',True),
    ('MHA_Story','My Hero Academia — Story',False),
    ('MHA_RPG','My Hero Academia — RPG',True),
    ('WWM_RPG','Where Winds Meet — RPG',True),
    ('Marvel_Story','Marvel — Story',False),
    ('Marvel_RPG','Marvel — RPG',True),
    ('Dragon_Ball_Story','Dragon Ball — Story',False),
    ('Dragon_Ball_RPG','Dragon Ball — RPG',True),
]
check(len(setup_packs)==17, 'Manifest lists all seventeen bot-specific Studio setup packs', str(len(setup_packs)))
index_rel=manifest_data.get('studio_setup_pack_index','Bot Setup/GoonPAI Studio Setup Packs - Index.md')
index_path=ROOT/index_rel
check(index_path.exists(), 'Studio setup pack index exists')
if index_path.exists():
    index_text=index_path.read_text(encoding='utf-8-sig')
    check(all(Path(rel).name in index_text for rel in setup_packs.values()), 'Studio setup index links every bot-specific pack')
for key, expected_name, is_rpg in expected_setup_bots:
    rel=setup_packs.get(key,'')
    pack_path=ROOT/rel if rel else ROOT/'__missing_studio_pack__'
    check(bool(rel) and pack_path.exists(), f'{expected_name} Studio setup pack exists')
    if not pack_path.exists():
        continue
    pack=pack_path.read_text(encoding='utf-8-sig')
    check(f'# {expected_name} — GoonPAI Studio Setup and Copy Pack' in pack, f'{expected_name} pack identity matches')
    tagline_match=re.search(r'\*\*Public tagline\*\*.*?\x60\x60\x60text\n(.*?)\n\x60\x60\x60',pack,re.S)
    check(bool(tagline_match), f'{expected_name} has a standalone tagline block')
    if tagline_match:
        check(len(tagline_match.group(1))<=200, f'{expected_name} tagline is within 200 characters', str(len(tagline_match.group(1))))
    tag_match=re.search(r'\*\*Tags\*\*\s+\x60\x60\x60text\n(.*?)\n\x60\x60\x60',pack,re.S)
    check(bool(tag_match), f'{expected_name} has an ordered Studio tag block')
    tags=[x.strip() for x in tag_match.group(1).splitlines() if x.strip()] if tag_match else []
    if is_rpg:
        check(2<=len(tags)<=12 and tags[-2:]==['RPG','Game'], f'{expected_name} RPG tag slots end in RPG and Game', str(tags))
    else:
        check(len(tags)<=10 and 'RPG' not in tags and 'Game' not in tags, f'{expected_name} Story tags leave RPG-reserved slots unused', str(tags))
    summary_match=re.search(r'\*\*Lorebook summary\*\*.*?\x60\x60\x60text\n(.*?)\n\x60\x60\x60',pack,re.S)
    check(bool(summary_match), f'{expected_name} has a Lorebook summary block')
    if summary_match:
        check(len(summary_match.group(1))<=600, f'{expected_name} primary Lorebook summary is within 600 characters', str(len(summary_match.group(1))))
    for alt_summary in re.findall(r'\*\*Alternative Lorebook summary.*?\x60\x60\x60text\n(.*?)\n\x60\x60\x60',pack,re.S):
        check(len(alt_summary)<=600, f'{expected_name} alternate Lorebook summary is within 600 characters', str(len(alt_summary)))
    refs=re.findall(r'- \x60(.+?\.json)\x60 — \d+ entries',pack)
    check(bool(refs), f'{expected_name} documents its exact Lorebook attachment files')
    for rel_ref in refs:
        check((ROOT/rel_ref).exists(), f'{expected_name} attachment exists: {rel_ref}')

    if key=='WWM_RPG':
        check('226 entries' in pack and '209 entries' in pack, f'{expected_name} names its 226-entry System and 209-entry Universal source books')
    sheet_match=re.search(r'\*\*Character Sheet.*?\*\*\s+\x60\x60\x60text\n(ON|OFF)\n\x60\x60\x60',pack,re.S)
    check(bool(sheet_match), f'{expected_name} Character Sheet state is specified')
    if sheet_match:
        check(sheet_match.group(1)==('ON' if is_rpg else 'OFF'), f'{expected_name} Character Sheet matches Story/RPG policy')
    for key_name in ['Bonds','Scene / World','People / Cast','Choices']:
        check(key_name in pack, f'{expected_name} specifies {key_name}')
    check('Allow readers to use their own API key: ON' in pack, f'{expected_name} records reader-supplied API-key access ON')
    check('Georgia, serif' in pack and '**Name font**' in pack and 'Serif' in pack, f'{expected_name} preserves Creator Notes and Serif Look guidance')
    check('Private' in pack and 'OFF' in pack and 'Show Lorebook entries publicly' in pack, f'{expected_name} records privacy controls')
    check('fta/kimi/k3' in pack and 'fta/zai/glm-5.3' in pack, f'{expected_name} includes both runtime model identifiers')
    if key in {'WWM_RPG','Marvel_Story','Marvel_RPG','Dragon_Ball_Story','Dragon_Ball_RPG'}:
        check(bool(re.search(r'\*\*Theme song\*\*.*?SoundCloud only',pack,re.S)) and ('leave blank until a suitable SoundCloud track has been verified' in pack or 'unassigned until a real SoundCloud track is confirmed' in pack), f'{expected_name} keeps an unverified SoundCloud theme unassigned')
        check('Do not substitute Spotify, Apple Music, YouTube' in pack, f'{expected_name} does not substitute non-SoundCloud music services')
    else:
        check(bool(re.search(r'https?://(?:m\.)?soundcloud\.com/',pack)), f'{expected_name} uses a SoundCloud theme song link')
    check('data.tags' in pack and 'data.character_book.description' in pack and 'data.extensions.goonpai' in pack, f'{expected_name} documents V2 / Studio field separation')
    check('never claim that a studio-only setting has been applied' in pack.lower(), f'{expected_name} distinguishes intended settings from live platform state')
# Master-instruction guardrails for manual Studio metadata and reader-supplied keys remain active.
master_pack=(ROOT/'Bot Setup/GoonPAI Bot Creation Master Instructions.docx.txt').read_text(encoding='utf-8')
check('Reader-supplied custom API-key access is ON' in master_pack, 'Master Instructions preserve reader-supplied API-key access ON')
check('omit data.tags entirely' in master_pack and 'omit data.character_book.description entirely' in master_pack and 'omit the whole data.extensions.goonpai block' in master_pack, 'Master Instructions mandate manual-only tagline, tags and Lorebook summaries')

# Franchise-wide MHA chat theme: one shared stylesheet, optional source links, no generated/embedded artwork.
theme_meta=manifest_data.get('chat_themes',{}).get('themes',{}).get('my_hero_academia',{})
theme_css_rel=theme_meta.get('css_path','Bots/My Hero Academia/Chat Theme/MHA.Chat Theme.css')
theme_src_rel=theme_meta.get('background_sources_path')
theme_css_path=ROOT/theme_css_rel
check(theme_css_path.exists(), 'MHA franchise-wide chat theme CSS exists')
check(not theme_src_rel, 'MHA source links remain in the project manifest without a separate .md source note')
if theme_css_path.exists():
    css=theme_css_path.read_text(encoding='utf-8')
    check(len(css)<20000, 'MHA chat theme CSS is below 20,000 characters', f'{len(css)} characters')
    check(':root' in css and '[data-theme="light"]' in css, 'MHA chat theme defines dark and light palettes')
    check('url(' not in css.lower() and '@import' not in css.lower() and '@font-face' not in css.lower() and '@media' not in css.lower(), 'MHA chat theme CSS contains no prohibited image imports or at-rules')
check(theme_meta.get('shared_by')==['My Hero Academia — Story','My Hero Academia — RPG'], 'MHA chat theme is one franchise-wide shared theme')
check(theme_meta.get('background_images_packaged')==[], 'MHA theme manifest does not claim un-packaged background files')

# Enforce the deployment prompt limit across every exported bot card, not only named projects.
card_paths=sorted(ROOT.glob('Bots/**/Full bot .json exports/*.json'))
check(len(card_paths)==17, 'Expected seventeen deployed bot card exports', f'{len(card_paths)} found')
for card_path in card_paths:
    try:
        card=json.loads(card_path.read_text(encoding='utf-8-sig'))
        prompt=card.get('data',{}).get('system_prompt','')
        check(isinstance(prompt,str) and bool(prompt), f'Deployment prompt present: {card_path.name}')
        check(isinstance(prompt,str) and len(prompt)<=max_deployment_prompt_chars, f'Deployment prompt within the manifest effective-reading window: {card_path.name}', f'{len(prompt) if isinstance(prompt,str) else "non-string"} / {max_deployment_prompt_chars}')
        data=card.get('data',{})
        card_name=data.get('name','')
        prompt_sources={
            'Genshin Impact — RPG':'Bots/Genshin Impact/Behavior Prompts/GI.RPG Full Behavior Prompt.txt',
            'Genshin Impact — Story':'Bots/Genshin Impact/Behavior Prompts/GI.Story Full Behavior Prompt.txt',
            'Harry Potter 1991 — RPG':'Bots/Harry Potter/Behavior Prompts/HP.1991 RPG Full Behavior Prompt.txt',
            'Harry Potter 1991 — Story':'Bots/Harry Potter/Behavior Prompts/HP.1991 Story Full Behavior Prompt.txt',
            'Harry Potter Hybrid 1991 — RPG':'Bots/Harry Potter/Behavior Prompts/HP.Hybrid RPG Full Behavior Prompt.txt',
            'Harry Potter Hybrid 1991 — Story':'Bots/Harry Potter/Behavior Prompts/HP.Hybrid Story Full Behavior Prompt.txt',
            'Hogwarts Legacy 1890 — RPG':'Bots/Harry Potter/Behavior Prompts/HP.1890 RPG Full Behavior Prompt.txt',
            'Hogwarts Legacy 1890 — Story':'Bots/Harry Potter/Behavior Prompts/HP.1890 Story Full Behavior Prompt.txt',
            'Jujutsu Kaisen — RPG':'Bots/Jujutsu Kaisen/Behavior Prompts/JJK.RPG Full Behavior Prompt.txt',
            'Jujutsu Kaisen — Story':'Bots/Jujutsu Kaisen/Behavior Prompts/JJK.Story Full Behavior Prompt.txt',
            'My Hero Academia — RPG':'Bots/My Hero Academia/Behavior Prompts/MHA.RPG Full Behavior Prompt.txt',
            'My Hero Academia — Story':'Bots/My Hero Academia/Behavior Prompts/MHA.Story Full Behavior Prompt.txt',
            'Where Winds Meet — RPG':'Bots/Where Winds Meet/Behavior Prompts/WWM.RPG Bot Behavior Prompt.txt',
            'Marvel — Story':'Bots/Marvel/Behavior Prompts/Marvel.Story Full Behavior Prompt.txt',
            'Marvel — RPG':'Bots/Marvel/Behavior Prompts/Marvel.RPG Full Behavior Prompt.txt',
            'Dragon Ball — Story':'Bots/Dragon Ball/Behavior Prompts/DB.Story Full Behavior Prompt.txt',
            'Dragon Ball — RPG':'Bots/Dragon Ball/Behavior Prompts/DB.RPG Full Behavior Prompt.txt',
        }
        source_rel=prompt_sources.get(card_name,'')
        check(bool(source_rel), f'Deployment prompt source is mapped: {card_name or card_path.name}')
        if source_rel:
            source_path=ROOT/source_rel
            check(source_path.exists(), f'Deployment prompt source exists: {source_rel}')
            if source_path.exists() and isinstance(prompt,str):
                source_body=source_path.read_text(encoding='utf-8-sig')
                if card_name=='Where Winds Meet — RPG':
                    check(prompt.endswith(source_body), 'WWM card retains its complete bot-prompt source after the required-Lorebooks header')
                else:
                    check(prompt.startswith(source_body), f'{card_name} card retains its complete bot-prompt source before its card-specific addendum')
                check('x`x`' not in source_body and 'x`x`' not in prompt, f'{card_name} prompt has no stray editing marker')
        card_json_text=json.dumps(card,ensure_ascii=False)
        check(not re.search(r'PLAYER-ONLY HIGH-POWER START|PRIVATE USER-SIDE PROFILE',card_json_text,re.I), f'{card_name} card contains no private player-side starting profile')
    except Exception as ex:
        check(False, f'Deployment card parse: {card_path.name}', str(ex))

# WWM RPG Character Card V2: source attachment split, portability snapshot and field standards.
wwm_card_path=ROOT/'Bots/Where Winds Meet/Full bot .json exports/Where Winds Meet — RPG.json'
wwm_system_path=ROOT/'Bots/Where Winds Meet/Deployment Lorebooks/WWM.RPG System Lorebook.json'
wwm_universal_path=ROOT/'Bots/Where Winds Meet/Deployment Lorebooks/WWM.Universal Lorebook.json'
if wwm_card_path.exists():
    try:
        wwm_card=json.loads(wwm_card_path.read_text(encoding='utf-8-sig'))
        wwm_data=wwm_card.get('data',{})
        check(wwm_card.get('spec')=='chara_card_v2' and wwm_card.get('spec_version')=='2.0', 'Where Winds Meet RPG uses chara_card_v2')
        check(wwm_data.get('name')=='Where Winds Meet — RPG', 'Where Winds Meet RPG card name is correct')
        check(not any(k.lower() in {'avatar','image','image_url','portrait'} for k in wwm_data), 'Where Winds Meet RPG image remains unassigned in V2 import')
        wwm_greetings=wwm_data.get('alternate_greetings',[])
        check(len(wwm_greetings)==9, 'Where Winds Meet RPG has nine alternate greetings')
        check(all('{{char}}' not in str(x) for x in wwm_greetings), 'Where Winds Meet RPG greetings do not use char placeholder')
        check(all(len(str(x))>=1700 for x in wwm_greetings), 'Where Winds Meet RPG greetings meet expanded catalogue length baseline', str([len(str(x)) for x in wwm_greetings]))
        check(all(not re.search(r'^[A-Z][^\n]{0,50}:', str(g).rstrip().split('\n')[-1]) and not str(g).rstrip().endswith(('”','"')) for g in wwm_greetings), 'Where Winds Meet RPG greetings end in narration, not spoken dialogue')
        check(len(wwm_data.get('description',''))>=6000, 'Where Winds Meet RPG has a full-length Description', str(len(wwm_data.get('description',''))))
        check(len(wwm_data.get('personality',''))>=600, 'Where Winds Meet RPG has a developed Personality field', str(len(wwm_data.get('personality',''))))
        check(len(wwm_data.get('scenario',''))>=700, 'Where Winds Meet RPG has a developed Scenario field', str(len(wwm_data.get('scenario',''))))
        check(len(wwm_data.get('first_mes',''))>=1800 and wwm_data.get('first_mes','').rstrip().endswith('?'), 'Where Winds Meet RPG has a substantial answerable First Message', str(len(wwm_data.get('first_mes',''))))
        check(len(wwm_data.get('mes_example',''))>=1400 and wwm_data.get('mes_example','').rstrip().endswith('?'), 'Where Winds Meet RPG has expanded answerable Example Dialogue', str(len(wwm_data.get('mes_example',''))))
        wwm_notes=wwm_data.get('creator_notes','')
        check(len(wwm_notes)>=7000 and '<div' in wwm_notes and 'style=' in wwm_notes, 'Where Winds Meet RPG has substantial styled HTML Creator Notes', str(len(wwm_notes)))
        check(all(x in wwm_notes for x in ('Kimi K3','GLM 5.3','SoundCloud','Georgia')), 'Where Winds Meet RPG Creator Notes include runtime, soundtrack and visual direction')
        wwm_extensions=wwm_data.get('extensions',{})
        check('tags' not in wwm_data, 'Where Winds Meet RPG omits Studio bot-level tags from import JSON')
        check('description' not in wwm_data.get('character_book',{}), 'Where Winds Meet RPG omits Studio Lorebook summary from import JSON')
        check('goonpai' not in wwm_extensions, 'Where Winds Meet RPG omits GoonPAI-only Studio metadata from import JSON')
        wwm_book=wwm_data.get('character_book',{})
        wwm_entries=wwm_book.get('entries',[])
        check(len(wwm_entries)==435, 'Where Winds Meet RPG portability snapshot contains 435 entries', str(len(wwm_entries)))
        check(len({x.get('id') for x in wwm_entries})==len(wwm_entries), 'Where Winds Meet RPG portability entry IDs are unique')
        wwm_universal_marked=sum(1 for x in wwm_entries if x.get('extensions',{}).get('goonpai_book')=='WWM.Universal Lorebook')
        wwm_system_marked=sum(1 for x in wwm_entries if x.get('extensions',{}).get('goonpai_book')=='WWM.RPG System Lorebook')
        check(wwm_universal_marked==209 and wwm_system_marked==226, 'Where Winds Meet RPG portability snapshot preserves 209 Universal and 226 System source markers', f'{wwm_universal_marked} Universal / {wwm_system_marked} System')
        check('REQUIRED RPG MATERIALS' in wwm_data.get('system_prompt','') and '226-entry WWM RPG System Lorebook' in wwm_data.get('system_prompt','') and '209-entry WWM Universal Lorebook' in wwm_data.get('system_prompt',''), 'Where Winds Meet RPG prompt declares both separate required source books')
        check(not re.search(r'\b(?:MODEL|Model|Revision|Rev\.?)\s*#?\s*\d+\b', json.dumps(wwm_card,ensure_ascii=False)), 'Where Winds Meet RPG card has no internal Model/Revision labels')
        check('Nothing has been chosen for this opening' in str(wwm_greetings[-1]) if wwm_greetings else False, 'Where Winds Meet RPG AG9 is a genuinely open custom start')
    except Exception as ex:
        check(False, 'Where Winds Meet RPG Character Card V2 static validation', str(ex))
else:
    check(False, 'Where Winds Meet RPG Character Card V2 export exists')
if wwm_system_path.exists() and wwm_universal_path.exists():
    try:
        wwm_system_entries=json.loads(wwm_system_path.read_text(encoding='utf-8-sig'))
        wwm_universal_entries=json.loads(wwm_universal_path.read_text(encoding='utf-8-sig'))
        check(len(wwm_system_entries)==226, 'WWM RPG System source has 226 entries', str(len(wwm_system_entries)))
        check(len(wwm_universal_entries)==209, 'WWM Universal source has 209 entries', str(len(wwm_universal_entries)))
        check(not re.search(r'\b(?:MODEL|Model|Revision|Rev\.?)\s*#?\s*\d+\b', json.dumps(wwm_system_entries,ensure_ascii=False)), 'WWM RPG System source has no internal Model/Revision labels')
    except Exception as ex:
        check(False, 'WWM source Lorebook static validation', str(ex))
else:
    check(False, 'Both WWM source Lorebooks exist')

# Dragon Ball Story/RPG release architecture and Ki applicability checks.
db_universal_rel='Bots/Dragon Ball/Deployment Lorebooks/DB.Universal Lorebook.json'
db_system_rel='Bots/Dragon Ball/Deployment Lorebooks/DB.RPG System Lorebook.json'
db_universal_path=ROOT/db_universal_rel
db_system_path=ROOT/db_system_rel
if db_universal_path.exists() and db_system_path.exists():
    try:
        db_universal=json.loads(db_universal_path.read_text(encoding='utf-8-sig'))
        db_system=json.loads(db_system_path.read_text(encoding='utf-8-sig'))
        du_entries=db_universal.get('entries',[])
        ds_entries=db_system if isinstance(db_system,list) else db_system.get('entries',[])
        check(len(du_entries)==101, 'Dragon Ball Universal Lorebook has 101 factual entries', str(len(du_entries)))
        check(len(ds_entries)==148, 'Dragon Ball RPG System Lorebook has 148 mechanics entries', str(len(ds_entries)))
        check(len({x.get('id') for x in du_entries})==len(du_entries), 'Dragon Ball Universal entry IDs are unique')
        check(len({x.get('name') for x in du_entries})==len(du_entries), 'Dragon Ball Universal entry names are unique')
        check(all(x.get('enabled') is True and x.get('name','').startswith('DB.') and x.get('extensions',{}).get('goonpai_book')=='DB.Universal Lorebook' for x in du_entries), 'Dragon Ball Universal entries are enabled and correctly source-marked')
        check(len({x.get('id') for x in ds_entries})==len(ds_entries), 'Dragon Ball RPG System entry IDs are unique')
        check(len({x.get('name') for x in ds_entries})==len(ds_entries), 'Dragon Ball RPG System entry names are unique')
        check(all(x.get('enabled') is True and x.get('name','').startswith('DB.') and x.get('extensions',{}).get('goonpai_book')=='DB.RPG System Lorebook' for x in ds_entries), 'Dragon Ball RPG System entries are enabled and correctly source-marked')
        check(all(isinstance(x.get('key'),list) and x.get('key') and isinstance(x.get('tags'),list) and x.get('tags') for x in ds_entries), 'Dragon Ball RPG System entries have actual trigger arrays and tags')
        triggers=json.dumps([(x.get('key'),x.get('keysecondary'),x.get('tags')) for x in ds_entries],ensure_ascii=False)
        check(not re.search(r'Generic RPG|setting-independent|Generic-only',triggers,re.I), 'Dragon Ball RPG trigger metadata contains no generic/setting-independent residue')
        check('DRAGON BALL GLOBAL OVERRIDE' in next(x.get('content','') for x in ds_entries if x.get('name','').startswith('DB.001')), 'Dragon Ball RPG System has the global Ki/resource override')
        check('KI IS NOT MANA' in next(x.get('content','') for x in ds_entries if x.get('name','').startswith('DB.001')), 'Dragon Ball global override keeps Ki distinct from Mana')
        check(not re.search(r'PLAYER-ONLY HIGH-POWER START|PRIVATE USER-SIDE PROFILE',json.dumps(ds_entries,ensure_ascii=False),re.I), 'Dragon Ball public RPG System contains no private player profile')
        db_prompts={'Dragon Ball — Story':'Bots/Dragon Ball/Behavior Prompts/DB.Story Full Behavior Prompt.txt','Dragon Ball — RPG':'Bots/Dragon Ball/Behavior Prompts/DB.RPG Full Behavior Prompt.txt'}
        for db_name,prompt_rel in db_prompts.items():
            card_rel=f'Bots/Dragon Ball/Full bot .json exports/{db_name}.json'
            cp=ROOT/card_rel
            check(cp.exists(), f'{db_name} Character Card V2 export exists')
            if not cp.exists(): continue
            card=json.loads(cp.read_text(encoding='utf-8-sig'))
            data=card.get('data',{})
            check(card.get('spec')=='chara_card_v2' and card.get('spec_version')=='2.0', f'{db_name} is Character Card V2')
            check(data.get('name')==db_name, f'{db_name} card name matches')
            check(len(data.get('alternate_greetings',[]))==9 and all(len(str(g))>=1700 for g in data.get('alternate_greetings',[])), f'{db_name} has nine long-form alternate greetings')
            check(all('{{char}}' not in str(g) for g in data.get('alternate_greetings',[])) and '{{char}}' not in data.get('mes_example',''), f'{db_name} has no char placeholders in greetings/examples')
            check('tags' not in data and 'description' not in data.get('character_book',{}) and 'goonpai' not in data.get('extensions',{}), f'{db_name} omits Studio-only card fields')
            check(len(data.get('description',''))>=6000 and len(data.get('personality',''))>=600 and len(data.get('scenario',''))>=700 and len(data.get('first_mes',''))>=1800 and len(data.get('mes_example',''))>=1400, f'{db_name} card fields meet length baselines')
            check(len(data.get('creator_notes',''))>=7000 and all(x in data.get('creator_notes','') for x in ('Kimi K3','GLM 5.3','SoundCloud','Georgia')), f'{db_name} Creator Notes are full-length and contain runtime guidance')
            prompt_path=ROOT/prompt_rel
            check(prompt_path.exists(), f'{db_name} behaviour prompt source exists')
            if prompt_path.exists():
                source_prompt=prompt_path.read_text(encoding='utf-8-sig')
                check(data.get('system_prompt','').startswith(source_prompt), f'{db_name} card embeds its full behaviour prompt')
            card_text=json.dumps(card,ensure_ascii=False)
            check(not re.search(r'PLAYER-ONLY HIGH-POWER START|PRIVATE USER-SIDED PROFILE',card_text,re.I), f'{db_name} has no private player-profile leakage')
            entries=data.get('character_book',{}).get('entries',[])
            if db_name=='Dragon Ball — Story':
                check(len(entries)==101, 'Dragon Ball Story card embeds the 101-entry Universal Lorebook')
                check(all(x.get('extensions',{}).get('goonpai_book')=='DB.Universal Lorebook' for x in entries), 'Dragon Ball Story embeds only factual Universal entries')
                check('Apply DB.RPG System Lorebook' not in data.get('system_prompt','') and 'always-on RPG' not in data.get('system_prompt','').lower(), 'Dragon Ball Story prompt excludes RPG mechanics')
            else:
                check(len(entries)==249, 'Dragon Ball RPG card embeds 249 portability entries', str(len(entries)))
                counts={name:sum(1 for x in entries if x.get('extensions',{}).get('goonpai_book')==name) for name in ('DB.Universal Lorebook','DB.RPG System Lorebook')}
                check(counts=={'DB.Universal Lorebook':101,'DB.RPG System Lorebook':148}, 'Dragon Ball RPG snapshot contains 101 Universal + 148 System entries', str(counts))
                check('DB.RPG System Lorebook' in data.get('system_prompt','') and 'DB.Universal Lorebook' in data.get('system_prompt',''), 'Dragon Ball RPG prompt declares both source books')
                check('Power Resource is Not Applicable' in data.get('system_prompt',''), 'Dragon Ball RPG prompt defines non-Ki resource handling')
                check('[STATUS — STANDARD MODE]' in data.get('first_mes','') and all('[STATUS — STANDARD MODE]' in str(x) for x in data.get('alternate_greetings',[])), 'Dragon Ball RPG primary and alternate openings include their mandatory status footer')
        user_master=ROOT/'Bots/Dragon Ball/Behavior Prompts/DB.User-Sided RPG Master Behavior Prompt.txt'
        check(user_master.exists(), 'Dragon Ball private player-side master prompt exists')
        if user_master.exists():
            ut=user_master.read_text(encoding='utf-8-sig')
            check(len(ut)<=120000 and 'PLAYER-ONLY HIGH-POWER START' in ut, 'Dragon Ball private user-side profile remains separately stored and within storage limit')
    except Exception as ex:
        check(False, 'Dragon Ball Story/RPG static validation', str(ex))
else:
    check(False, 'Both Dragon Ball source Lorebooks exist')

# Marvel Story/RPG release architecture: factual and executable Lorebooks stay separate.
marvel_universal_rel='Bots/Marvel/Deployment Lorebooks/MAR.Universal Lorebook.json'
marvel_system_rel='Bots/Marvel/Deployment Lorebooks/MAR.RPG System Lorebook.json'
marvel_universal_path=ROOT/marvel_universal_rel
marvel_system_path=ROOT/marvel_system_rel
if marvel_universal_path.exists() and marvel_system_path.exists():
    try:
        marvel_universal=json.loads(marvel_universal_path.read_text(encoding='utf-8-sig'))
        marvel_system=json.loads(marvel_system_path.read_text(encoding='utf-8-sig'))
        mu_entries=marvel_universal.get('entries',[])
        ms_entries=marvel_system if isinstance(marvel_system,list) else marvel_system.get('entries',[])
        check(len(mu_entries)==77, 'Marvel Universal Lorebook has 77 factual entries', str(len(mu_entries)))
        check(len(ms_entries)==148, 'Marvel RPG System Lorebook has 148 executable entries', str(len(ms_entries)))
        check(len({x.get('id') for x in mu_entries})==len(mu_entries), 'Marvel Universal entry IDs are unique')
        check(len({x.get('name') for x in mu_entries})==len(mu_entries), 'Marvel Universal entry names are unique')
        check(all(x.get('name','').startswith('MAR.') and x.get('extensions',{}).get('goonpai_book')=='MAR.Universal Lorebook' for x in mu_entries), 'Marvel Universal entries carry MAR prefix and correct source-book marker')
        check(all(x.get('enabled') is True for x in mu_entries), 'Marvel Universal entries are all enabled')
        check(len({x.get('id') for x in ms_entries})==len(ms_entries), 'Marvel RPG System entry IDs are unique')
        check(len({x.get('name') for x in ms_entries})==len(ms_entries), 'Marvel RPG System entry names are unique')
        check(all(x.get('name','').startswith('MAR.') and x.get('extensions',{}).get('goonpai_book')=='MAR.RPG System Lorebook' for x in ms_entries), 'Marvel RPG System entries carry MAR prefix and correct source-book marker')
        check(all(x.get('enabled') is True for x in ms_entries), 'Marvel RPG System entries are all enabled')
        check(all(isinstance(x.get('key'),list) and x.get('key') and isinstance(x.get('tags'),list) and x.get('tags') for x in ms_entries), 'Marvel RPG System entries contain actual primary triggers and tags')
        trigger_text=json.dumps([(x.get('key'),x.get('keysecondary'),x.get('tags')) for x in ms_entries],ensure_ascii=False)
        check(not re.search(r'Generic RPG|setting-independent',trigger_text,re.I), 'Marvel RPG System trigger metadata contains no generic/setting-independent residue')
        check('MARVEL GLOBAL OVERRIDE' in next(x.get('content','') for x in ms_entries if x.get('name','').startswith('MAR.001')), 'Marvel RPG System applies the global source-specific Mana/resource override')
        check('characters without such a reserve have no Mana pool' in next(x.get('content','') for x in ms_entries if x.get('name','').startswith('MAR.001')), 'Marvel global resource override prevents universal Mana pools')
        check(not re.search(r'PLAYER-ONLY HIGH-POWER START|PRIVATE USER-SIDE PROFILE',json.dumps(marvel_system,ensure_ascii=False),re.I), 'Marvel public RPG System contains no private player starting package')
        marvel_prompt_paths={
            'Marvel — Story':'Bots/Marvel/Behavior Prompts/Marvel.Story Full Behavior Prompt.txt',
            'Marvel — RPG':'Bots/Marvel/Behavior Prompts/Marvel.RPG Full Behavior Prompt.txt',
        }
        for marvel_name, prompt_rel in marvel_prompt_paths.items():
            card_rel=f'Bots/Marvel/Full bot .json exports/{marvel_name}.json'
            card_path=ROOT/card_rel
            check(card_path.exists(), f'{marvel_name} Character Card V2 export exists')
            if not card_path.exists():
                continue
            card=json.loads(card_path.read_text(encoding='utf-8-sig'))
            data=card.get('data',{})
            check(card.get('spec')=='chara_card_v2' and card.get('spec_version')=='2.0', f'{marvel_name} uses Character Card V2')
            check(data.get('name')==marvel_name, f'{marvel_name} card name matches')
            check(len(data.get('alternate_greetings',[]))==9, f'{marvel_name} has exactly nine alternate greetings')
            check(all(len(str(g))>=1700 for g in data.get('alternate_greetings',[])), f'{marvel_name} alternate greetings meet the 1,700-character baseline')
            check(all('{{char}}' not in str(g) for g in data.get('alternate_greetings',[])) and '{{char}}' not in data.get('mes_example',''), f'{marvel_name} does not use char placeholders in greetings or examples')
            check(not any(k.lower() in {'avatar','image','image_url','portrait'} for k in data), f'{marvel_name} avatar remains unassigned in the import')
            check('tags' not in data and 'description' not in data.get('character_book',{}) and 'goonpai' not in data.get('extensions',{}), f'{marvel_name} omits Studio-only payload fields')
            check(len(data.get('description',''))>=6000 and len(data.get('personality',''))>=600 and len(data.get('scenario',''))>=700 and len(data.get('first_mes',''))>=1800 and len(data.get('mes_example',''))>=1400, f'{marvel_name} core V2 character fields meet catalogue length baselines')
            notes=data.get('creator_notes','')
            check(len(notes)>=7000 and all(x in notes for x in ('Kimi K3','GLM 5.3','SoundCloud','Georgia')), f'{marvel_name} Creator Notes are full-length and include runtime/presentation guidance')
            prompt=data.get('system_prompt','')
            check(len(prompt)<=28000, f'{marvel_name} deployment prompt fits the 28,000-character window')
            prompt_path=ROOT/prompt_rel
            check(prompt_path.exists(), f'{marvel_name} behaviour prompt source exists')
            if prompt_path.exists():
                prompt_source=prompt_path.read_text(encoding='utf-8-sig')
                check(prompt.startswith(prompt_source), f'{marvel_name} card embeds its complete behaviour prompt')
            card_text=json.dumps(card,ensure_ascii=False)
            check(not re.search(r'PLAYER-ONLY HIGH-POWER START|PRIVATE USER-SIDE PROFILE',card_text,re.I), f'{marvel_name} card contains no private player-side profile')
            entries=data.get('character_book',{}).get('entries',[])
            if marvel_name=='Marvel — Story':
                check(len(entries)==77, 'Marvel Story embeds only the 77-entry factual Universal Lorebook', str(len(entries)))
                check(all(x.get('extensions',{}).get('goonpai_book')=='MAR.Universal Lorebook' for x in entries), 'Marvel Story embedded entries are factual-source only')
                check('MAR.RPG System Lorebook' not in prompt, 'Marvel Story prompt excludes RPG mechanics')
                check(data.get('first_mes','').rstrip().endswith('?') and data.get('mes_example','').rstrip().endswith('?'), 'Marvel Story first message and example end with answerable prompts')
            else:
                check(len(entries)==225, 'Marvel RPG embeds 225 portability entries', str(len(entries)))
                check(len({x.get('id') for x in entries})==225, 'Marvel RPG portability snapshot entry IDs are unique')
                book_counts={name:sum(1 for x in entries if x.get('extensions',{}).get('goonpai_book')==name) for name in ('MAR.Universal Lorebook','MAR.RPG System Lorebook')}
                check(book_counts=={'MAR.Universal Lorebook':77,'MAR.RPG System Lorebook':148}, 'Marvel RPG portability snapshot retains 77 Universal + 148 System entries', str(book_counts))
                check('MAR.RPG System Lorebook' in prompt and 'MAR.Universal Lorebook' in prompt, 'Marvel RPG prompt declares both separate source Lorebooks')
                check('no universal marvel mana pool' in prompt.lower(), 'Marvel RPG prompt prevents a universal Mana assumption')
                check('Power Resource: Not Applicable' in prompt, 'Marvel RPG prompt defines non-Mana resource handling')
                check(data.get('first_mes','').find('[STATUS — STANDARD MODE]')>=0, 'Marvel RPG opening includes mandatory status footer')
            # Exact source/card entry parity uses the source-book marker and source entry name.
            universal_embedded=[x for x in entries if x.get('extensions',{}).get('goonpai_book')=='MAR.Universal Lorebook']
            system_embedded=[x for x in entries if x.get('extensions',{}).get('goonpai_book')=='MAR.RPG System Lorebook']
            source_u={x.get('name'):x for x in mu_entries}
            source_s={x.get('name'):x for x in ms_entries}
            card_u={x.get('name'):x for x in universal_embedded}
            card_s={x.get('name'):x for x in system_embedded}
            check(set(card_u)==set(source_u), f'{marvel_name} embedded Universal entry names match source')
            check(set(card_s)==(set(source_s) if marvel_name=='Marvel — RPG' else set()), f'{marvel_name} embedded System entry names match source architecture')
            for n, source_entry in source_u.items():
                target=card_u.get(n)
                if target:
                    check(target.get('content')==source_entry.get('content') and target.get('keys')==source_entry.get('keys'), f'{marvel_name} Universal source parity: {n}')
            for n, source_entry in source_s.items():
                target=card_s.get(n)
                if target:
                    check(target.get('content')==source_entry.get('content') and target.get('key')==source_entry.get('key') and target.get('tags')==source_entry.get('tags'), f'{marvel_name} RPG System source parity: {n}')
        user_master_path=ROOT/'Bots/Marvel/Behavior Prompts/Marvel.User-Sided RPG Master Behavior Prompt.txt'
        check(user_master_path.exists(), 'Marvel private player-side master prompt exists')
        if user_master_path.exists():
            user_master_text=user_master_path.read_text(encoding='utf-8-sig')
            check(len(user_master_text)<=120000, 'Marvel user-sided master is within the reported 120,000-character storage limit', str(len(user_master_text)))
            check('PLAYER-ONLY HIGH-POWER START' in user_master_text and 'Total Level 20' in user_master_text, 'Marvel private user-side profile remains in its separate master only')
        notes_path=ROOT/'Bot Setup/Creator Notes/Marvel RPG.html'
        notes_text=notes_path.read_text(encoding='utf-8-sig') if notes_path.exists() else ''
        rpg_card=json.loads((ROOT/'Bots/Marvel/Full bot .json exports/Marvel — RPG.json').read_text(encoding='utf-8-sig')) if (ROOT/'Bots/Marvel/Full bot .json exports/Marvel — RPG.json').exists() else {}
        check(bool(notes_text) and notes_text==rpg_card.get('data',{}).get('creator_notes',''), 'Marvel RPG Creator Notes standalone HTML exactly matches its card field')
    except Exception as ex:
        check(False, 'Marvel Story/RPG static validation', str(ex))
else:
    check(False, 'Both Marvel source Lorebooks exist')

# Where Winds Meet shared chat theme — standalone presentation asset.
wwm_theme_rel=manifest_data.get('chat_themes',{}).get('themes',{}).get('where_winds_meet',{}).get('css_path','')
if wwm_theme_rel:
    wwm_theme_path=ROOT/wwm_theme_rel
    if wwm_theme_path.exists():
        wwm_css=wwm_theme_path.read_text(encoding='utf-8')
        check(len(wwm_css)<20000, 'WWM chat theme stays below the 20,000-character limit', str(len(wwm_css)))
        check(':root {' in wwm_css and '[data-theme="light"] {' in wwm_css, 'WWM chat theme defines dark and light palettes')
        check(not re.search(r'url\s*\(|@import|@font-face|@media',wwm_css,re.I), 'WWM chat theme contains no URL or prohibited external/unsupported CSS directives')
        wwm_setup_rel=manifest_data.get('studio_setup_packs',{}).get('WWM_RPG','')
        wwm_setup_text=(ROOT/wwm_setup_rel).read_text(encoding='utf-8') if wwm_setup_rel and (ROOT/wwm_setup_rel).exists() else ''
        check(wwm_theme_rel in wwm_setup_text, 'WWM Studio setup pack identifies the shared chat stylesheet')
    else:
        check(False, 'WWM shared chat stylesheet exists', wwm_theme_rel)
else:
    check(False, 'WWM shared chat stylesheet is registered in the project manifest')

# Harry Potter has one shared franchise stylesheet across its six deployed bots.
hp_theme_rel=manifest_data.get('chat_themes',{}).get('themes',{}).get('harry_potter',{}).get('css_path','')
if hp_theme_rel:
    hp_theme_path=ROOT/hp_theme_rel
    if hp_theme_path.exists():
        hp_css=hp_theme_path.read_text(encoding='utf-8')
        check(len(hp_css)<20000, 'HP shared chat theme stays below the 20,000-character limit', str(len(hp_css)))
        check(':root {' in hp_css and '[data-theme="light"] {' in hp_css, 'HP shared chat theme defines dark and light palettes')
        check(not re.search(r'url\s*\(|@import|@font-face|@media',hp_css,re.I), 'HP shared chat theme contains no URL or prohibited external/unsupported CSS directives')
        hp_setup_paths=[
            'Bot Setup/Harry_Potter_1991_-_Story Studio Setup.md',
            'Bot Setup/Harry_Potter_1991_-_RPG Studio Setup.md',
            'Bot Setup/Hogwarts_Legacy_1890_-_Story Studio Setup.md',
            'Bot Setup/Hogwarts_Legacy_1890_-_RPG Studio Setup.md',
            'Bot Setup/Harry_Potter_Hybrid_1991_-_Story Studio Setup.md',
            'Bot Setup/Harry_Potter_Hybrid_1991_-_RPG Studio Setup.md',
        ]
        for hp_setup_rel in hp_setup_paths:
            hp_setup_path=ROOT/hp_setup_rel
            hp_setup_text=hp_setup_path.read_text(encoding='utf-8') if hp_setup_path.exists() else ''
            check(hp_theme_rel in hp_setup_text, f'HP setup pack references the single shared theme: {hp_setup_path.name}')
    else:
        check(False, 'HP shared franchise chat stylesheet exists', hp_theme_rel)
else:
    check(False, 'HP shared franchise chat stylesheet is registered in the project manifest')

# Shared franchise chat-theme integrity: one stylesheet per deployed franchise.
def _theme_contrast_ratio(foreground, background):
    def _relative_luminance(value):
        channels=[int(value[i:i+2],16)/255 for i in (1,3,5)]
        channels=[v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4 for v in channels]
        return 0.2126*channels[0]+0.7152*channels[1]+0.0722*channels[2]
    first=_relative_luminance(foreground)
    second=_relative_luminance(background)
    return (max(first,second)+0.05)/(min(first,second)+0.05)

theme_specs=[
    ('genshin_impact','Bots/Genshin Impact/Chat Theme/GI.Chat Theme.css',['Genshin_Story','Genshin_RPG']),
    ('harry_potter','Bots/Harry Potter/Chat Theme/HP.Chat Theme.css',['HP_1991_Story','HP_1991_RPG','HP_1890_Story','HP_1890_RPG','HP_Hybrid_Story','HP_Hybrid_RPG']),
    ('jujutsu_kaisen','Bots/Jujutsu Kaisen/Chat Theme/JJK.Chat Theme.css',['JJK_Story','JJK_RPG']),
    ('my_hero_academia','Bots/My Hero Academia/Chat Theme/MHA.Chat Theme.css',['MHA_Story','MHA_RPG']),
    ('where_winds_meet','Bots/Where Winds Meet/Chat Theme/WWM.Chat Theme.css',['WWM_RPG']),
    ('marvel','Bots/Marvel/Chat Theme/MAR.Chat Theme.css',['Marvel_Story','Marvel_RPG']),
    ('dragon_ball','Bots/Dragon Ball/Chat Theme/DB.Chat Theme.css',['Dragon_Ball_Story','Dragon_Ball_RPG']),
]
theme_variable_names={
    '--color-page','--color-surface','--color-raised','--color-line','--color-ink','--color-muted',
    '--color-accent','--color-accent-ink','--color-accent-soft','--color-mint','--color-warn',
    '--radius-panel','--radius-control','--font-display','--font-body','--font-mono',
    '--rp-speech','--rp-action','--rp-thought'
}
theme_allowed_props=set('color background background-color background-image background-position background-size background-repeat background-clip -webkit-background-clip -webkit-text-fill-color border border-color border-width border-style border-radius border-top border-right border-bottom border-left border-top-color border-right-color border-bottom-color border-left-color outline outline-color outline-width outline-style outline-offset box-shadow text-shadow font-family font-size font-weight font-style font-variant letter-spacing line-height text-transform text-decoration text-decoration-color text-decoration-line text-decoration-style text-decoration-thickness text-underline-offset opacity accent-color caret-color color-scheme filter backdrop-filter transform animation transition'.split())
theme_allowed_classes={'btn','btn-primary','btn-quiet','field','chip','chip-on','toggle','check','range','headline','label-mono','rp-text','rp-speech','rp-action','rp-thought','rp-quote','rp-heading','turn-root','turn-name','bubble','gp-sidebar','gp-topbar','gp-tabbar','gp-main','gp-card','gp-chat-header','composer'}
for theme_key,theme_rel,pack_keys in theme_specs:
    theme_meta=manifest_data.get('chat_themes',{}).get('themes',{}).get(theme_key,{})
    theme_path=ROOT/theme_rel
    check(theme_path.exists(), f'{theme_key} shared chat stylesheet exists', theme_rel)
    check(theme_meta.get('css_path')==theme_rel, f'{theme_key} theme path agrees with manifest metadata')
    if theme_path.exists():
        css=theme_path.read_text(encoding='utf-8-sig')
        check(len(css)<20000, f'{theme_key} CSS stays below 20,000 characters', str(len(css)))
        check(css.count('{')==css.count('}'), f'{theme_key} CSS braces are balanced')
        check(':root {' in css and '[data-theme="light"]' in css, f'{theme_key} CSS has dark and light palettes')
        for scheme_name, token_pattern in (
            ('dark',r':root\s*\{([^}]*)\}'),
            ('light',r'\[data-theme="light"\]\s*\{([^}]*)\}'),
        ):
            token_match=re.search(token_pattern,css,re.S)
            token_text=token_match.group(1) if token_match else ''
            color_tokens={name.lower():value for name,value in re.findall(r'--([a-z-]+)\s*:\s*(#[0-9a-f]{6})',token_text,re.I)}
            required_tokens={'color-page','color-surface','color-raised','color-ink','color-muted','color-accent','color-accent-ink'}
            heading_token=theme_meta.get('heading_text_token','color-accent')
            required_tokens.add(heading_token)
            complete_tokens=required_tokens.issubset(color_tokens)
            check(complete_tokens, f'{theme_key} {scheme_name} palette defines contrast-test color tokens')
            if complete_tokens:
                normal_text_ratios=[
                    _theme_contrast_ratio(color_tokens['color-ink'],color_tokens['color-page']),
                    _theme_contrast_ratio(color_tokens['color-ink'],color_tokens['color-surface']),
                    _theme_contrast_ratio(color_tokens['color-muted'],color_tokens['color-page']),
                    _theme_contrast_ratio(color_tokens['color-muted'],color_tokens['color-surface']),
                    _theme_contrast_ratio(color_tokens['color-accent-ink'],color_tokens['color-accent']),
                ]
                heading_ratios=[
                    _theme_contrast_ratio(color_tokens[heading_token],color_tokens['color-page']),
                    _theme_contrast_ratio(color_tokens[heading_token],color_tokens['color-surface']),
                    _theme_contrast_ratio(color_tokens[heading_token],color_tokens['color-raised']),
                ]
                check(min(normal_text_ratios)>=4.5, f'{theme_key} {scheme_name} normal text contrast is at least 4.5:1', f'minimum {min(normal_text_ratios):.2f}:1')
                check(min(heading_ratios)>=3.0, f'{theme_key} {scheme_name} large heading contrast is at least 3:1', f'minimum {min(heading_ratios):.2f}:1')
        check(not re.search(r'url\s*\(|@import|@font-face|@media|@supports|@document',css,re.I), f'{theme_key} CSS has no external URLs or prohibited at-rules')
        selector_ok=True
        property_ok=True
        rule_blocks=re.findall(r'([^{}]+)\{([^{}]*)\}',css)
        check(bool(rule_blocks), f'{theme_key} CSS contains parseable flat rules')
        for raw_selector, declaration_block in rule_blocks:
            raw_selector=re.sub(r'/\*.*?\*/','',raw_selector,flags=re.S)
            for item in raw_selector.strip().split(','):
                item=item.strip()
                if item in {':root','[data-theme="light"]'}:
                    continue
                parsed=re.fullmatch(r'(\.[a-z-]+)(?:\s+(\.[a-z-]+))?(?::(?:hover|focus-within|focus-visible))?(?:::(?:placeholder|selection|before|after))?',item)
                if not parsed or any(group[1:] not in theme_allowed_classes for group in parsed.groups() if group):
                    selector_ok=False
            for raw_declaration in declaration_block.split(';'):
                declaration=raw_declaration.strip()
                if not declaration:
                    continue
                prop, separator, value=declaration.partition(':')
                if not separator or (prop.strip() not in theme_allowed_props and prop.strip() not in theme_variable_names):
                    property_ok=False
        check(selector_ok, f'{theme_key} CSS selectors use the allowed component classes')
        check(property_ok, f'{theme_key} CSS declarations use the allowed properties and variables')
    for pack_key in pack_keys:
        setup_rel=manifest_data.get('studio_setup_packs',{}).get(pack_key,'')
        setup_path=ROOT/setup_rel if setup_rel else ROOT/'__missing_setup_pack__'
        setup_text=setup_path.read_text(encoding='utf-8-sig') if setup_path.exists() else ''
        check(bool(setup_rel) and setup_path.exists(), f'{theme_key} Studio setup pack exists: {pack_key}')
        check(theme_rel in setup_text, f'{pack_key} references its single shared franchise theme')

# Theme backgrounds are source references only unless a redistribution licence is recorded.
for image_franchise in ('My Hero Academia', 'Jujutsu Kaisen'):
    image_dir=ROOT/'Bots'/image_franchise/'Chat Theme'/'Images'
    image_files=list(image_dir.glob('*')) if image_dir.exists() else []
    check(not image_files, f'{image_franchise} theme folder contains no unlicensed packaged wallpaper binaries', ', '.join(p.name for p in image_files))
# Harry Potter RPG campaigns use distinct mechanics loads: safe 1991 versus full 1890/Hybrid.
hp_1991_system_path=ROOT/'Bots/Harry Potter/Deployment Lorebooks/HP.1991 RPG System Lorebook.json'
if hp_1991_system_path.exists():
    safe_entries=json.loads(hp_1991_system_path.read_text(encoding='utf-8-sig'))
    safe_text=json.dumps(safe_entries,ensure_ascii=False)
    check(len(safe_entries)==160, 'HP 1991-safe RPG System Lorebook has 160 entries', str(len(safe_entries)))
    check(not re.search(r'ancient magic|ancient mana',safe_text,re.I), 'HP 1991-safe RPG System contains zero Ancient Magic/Mana references')
    check(not re.search(r'\bAM\s+attunement\b',safe_text,re.I), 'HP 1991-safe RPG System contains no Ancient Magic attunement shorthand')
    check(len({x.get('id') for x in safe_entries})==len(safe_entries), 'HP 1991-safe RPG System IDs are unique')
    check(all(x.get('extensions',{}).get('goonpai_book')=='HP.1991 RPG System Lorebook' for x in safe_entries), 'HP 1991-safe RPG System entries carry the correct source-book marker')
else:
    check(False, 'HP 1991-safe RPG System Lorebook exists')
split_manifest_path=ROOT/'Bots/Harry Potter/Deployment Lorebooks/Lorebook Split Manifest.json'
if split_manifest_path.exists():
    split=json.loads(split_manifest_path.read_text(encoding='utf-8-sig'))
    full_system=split.get('shared_mechanics_lorebook',{})
    safe_system=split.get('non_hybrid_1991_mechanics_lorebook',{})
    check(int(full_system.get('entries',-1))==185, 'HP shared RPG System split manifest records 185 entries')
    check(set(full_system.get('attached_to',[]))=={'1890 RPG','Hybrid RPG'}, 'HP shared RPG System is attached only to 1890 and Hybrid')
    check(safe_system.get('path','').endswith('HP.1991 RPG System Lorebook.json') and int(safe_system.get('entries',-1))==160, 'HP 1991-safe System source is separately recorded')
    check(set(safe_system.get('attached_to',[]))=={'1991 RPG'}, 'HP safe System is attached only to 1991')
hp_cards=sorted((ROOT/'Bots/Harry Potter/Full bot .json exports').glob('*RPG.json'))
for card_path in hp_cards:
    card=json.loads(card_path.read_text(encoding='utf-8-sig'))
    data=card.get('data',{})
    prompt=data.get('system_prompt','')
    if 'Harry Potter 1991 — RPG' == data.get('name'):
        check('selected 1991-safe HP RPG System Lorebook' in prompt, 'HP 1991 prompt identifies its period-safe System Lorebook')
        check(not re.search(r'ancient magic|ancient mana',json.dumps(data,ensure_ascii=False),re.I), 'HP 1991 RPG card contains zero Ancient Magic/Mana references')
        check(not re.search(r'ancient magic|ancient mana|hogwarts legacy|hybrid timeline',json.dumps(data,ensure_ascii=False),re.I), 'HP 1991 RPG card contains no special-system or cross-era references')
        check(not re.search(r'\bAM\s+attunement\b',json.dumps(data,ensure_ascii=False),re.I), 'HP 1991 RPG card contains no Ancient Magic attunement shorthand')
    else:
        check('Ancient Magic Ability' in prompt and 'complete Ancient Magic' in prompt, f'{card_path.name} retains its setting-eligible special-system guidance')
        check('24d' in prompt or 'ability–mastery interaction' in prompt.lower(), f'{card_path.name} recognises the full System interaction matrix')

# User-sided source masters are not presumed to be paste-ready deployment prompts.
user_side_audit=manifest_data.get('user_side_master_prompt_audit',{})
check(int(user_side_audit.get('storage_limit_characters',-1))==120000, 'User-side storage limit recorded as 120,000 characters')
check(user_side_audit.get('user_side_effective_reading_window_characters') is None, 'Unverified user-side effective reading window is not guessed')
for user_master in user_side_audit.get('source_masters',[]):
    user_master_path=ROOT/user_master.get('path','')
    if user_master_path.exists():
        user_master_text=user_master_path.read_text(encoding='utf-8-sig')
        check(len(user_master_text)==int(user_master.get('characters',-1)), f"User-side source master character count: {user_master.get('setting')}", f"{len(user_master_text)} / {user_master.get('characters')}")
        if len(user_master_text)>120000:
            check(not user_master.get('storage_fit',False) and 'source/reference master only' in user_master.get('status',''), f"Oversized {user_master.get('setting')} master is not marked paste-ready")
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
        if p.exists():
            raw=p.read_bytes()
            blob_sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()
            check(int(item.get('size_bytes',-1))==len(raw), f'Manifest byte size: {item["path"]}', f'{len(raw)} / {item.get("size_bytes")}')
            check(item.get('git_blob_sha')==blob_sha, f'Manifest Git blob SHA: {item["path"]}')
    check(int(m.get('files_inventory_count',-1))==len(m.get('files',[])), 'Manifest inventory count matches its file list')
    def validate_lorebook_meta(label, record):
        if not isinstance(record, dict) or not record.get('path'):
            return
        lore_path=ROOT/record['path']
        check(lore_path.exists(), f'{label} Lorebook path exists', record['path'])
        if not lore_path.exists():
            return
        raw=lore_path.read_bytes()
        if 'size_bytes' in record:
            check(len(raw)==int(record['size_bytes']), f'{label} Lorebook byte size', f'{len(raw)} / {record.get("size_bytes")}')
        if record.get('sha256'):
            check(sha(lore_path)==record['sha256'], f'{label} Lorebook SHA-256', f'{sha(lore_path)} / {record.get("sha256")}')
        if 'entries' in record:
            try:
                payload=json.loads(raw.decode('utf-8-sig'))
                actual_entries=len(payload) if isinstance(payload,list) else len(payload.get('entries',[]))
                check(actual_entries==int(record['entries']), f'{label} Lorebook entry count', f'{actual_entries} / {record.get("entries")}')
            except Exception as ex:
                check(False, f'{label} Lorebook entry count parse', str(ex))

    # Primary setting/system Lorebook summaries.
    for setting_key, setting_record in m.get('system_lorebooks',{}).items():
        validate_lorebook_meta(f'{setting_key} system', setting_record)
    wwm_meta=m.get('system_lorebooks',{}).get('where_winds_meet',{})
    if wwm_meta.get('universal_path'):
        validate_lorebook_meta('Where Winds Meet Universal', {
            'path':wwm_meta.get('universal_path'),
            'entries':wwm_meta.get('universal_entries'),
            'size_bytes':wwm_meta.get('universal_size_bytes'),
        })

    # Genshin 7.2 Universal source/card parity, including the deliberately unassigned GI.259 gap.
    gi_meta=m.get('gi_setting_lorebooks',{})
    gi_source_path=gi_meta.get('setting_reference',{}).get('path')
    gi_universal_path=ROOT/gi_source_path if gi_source_path else None
    if gi_universal_path and gi_universal_path.exists():
        gi_universal=json.loads(gi_universal_path.read_text(encoding='utf-8-sig'))
        gi_entries=gi_universal.get('entries',[])
        gi_names=[entry.get('name','') for entry in gi_entries]
        check(len(gi_entries)==261, 'GI Universal source contains 261 entries', str(len(gi_entries)))
        check('GI.261 | Starsealed Edict — Event-Exclusive Catalyst' in gi_names, 'GI Universal includes the Version 7.2 Starsealed Edict entry')
        check('GI.262 | Version 7.2 World Quest and Meeting Point Unlocks' in gi_names, 'GI Universal includes exact Version 7.2 quest/Meeting Point unlocks')
        check(not any(name.startswith('GI.259 |') for name in gi_names), 'GI.259 remains an unassigned identifier gap')
        gi_audit=m.get('gi_freshness_audit',{})
        check(gi_audit.get('id_integrity',{}).get('missing_ids')==['GI.259'], 'GI manifest explicitly records the unassigned GI.259 gap')
        for bot_key in ('Genshin_Story','Genshin_RPG'):
            bot_meta=m.get('gi_bot_exports',{}).get('bots',{}).get(bot_key,{})
            card_path=ROOT/bot_meta.get('path','')
            check(card_path.exists(), f'{bot_key} card exists for Universal parity check')
            if card_path.exists():
                card=json.loads(card_path.read_text(encoding='utf-8-sig')).get('data',{})
                card_entries=card.get('character_book',{}).get('entries',[])
                universal_entries=[entry for entry in card_entries if entry.get('extensions',{}).get('goonpai_book')=='GI.Universal Lorebook']
                source_by_name={entry.get('name'):entry for entry in gi_entries}
                check(len(universal_entries)==261, f'{bot_key} embeds all 261 GI Universal entries', str(len(universal_entries)))
                card_by_name={entry.get('name'):entry for entry in universal_entries}
                check(set(card_by_name)==set(source_by_name), f'{bot_key} GI Universal entry names match source')
                for gi_name, source_entry in source_by_name.items():
                    card_entry=card_by_name.get(gi_name)
                    if card_entry:
                        check(card_entry.get('content')==source_entry.get('content') and card_entry.get('keys')==source_entry.get('keys'), f'{bot_key} Universal content/keys parity: {gi_name}')
    else:
        check(False, 'GI Universal source exists for 7.2 freshness validation')

    # Integrated factual setting books and the RPG System books they attach beside.
    for setting_key in ('gi_setting_lorebooks','jjk_setting_lorebooks','mha_setting_lorebooks'):
        setting_record=m.get(setting_key,{})
        validate_lorebook_meta(f'{setting_key} factual setting', setting_record.get('setting_reference',{}))
        validate_lorebook_meta(f'{setting_key} RPG mechanics', setting_record.get('shared_mechanics_lorebook',{}))

    # Harry Potter branched/standalone architecture summaries.
    hp_meta=m.get('hp_setting_lorebooks',{})
    for group_name in ('branched_lorebooks','standalone_masters'):
        for lore_name, lore_record in hp_meta.get(group_name,{}).items():
            validate_lorebook_meta(f'HP {group_name}/{lore_name}', lore_record)
    validate_lorebook_meta('HP shared RPG mechanics', hp_meta.get('shared_mechanics_lorebook',{}))
    hp_1991_variant=hp_meta.get('non_hybrid_1991_rpg_variant',{})
    validate_lorebook_meta('HP non-hybrid 1991 RPG mechanics', {
        'path':hp_1991_variant.get('system_lorebook_path'),
        'entries':hp_1991_variant.get('system_lorebook_entries'),
        'sha256':hp_meta.get('file_sha256',{}).get('HP.1991 RPG System Lorebook.json'),
    })
    hp_1991_standalone=hp_meta.get('non_hybrid_1991_standalone_master',{})
    validate_lorebook_meta('HP non-hybrid 1991 standalone setting master', {
        'path':hp_1991_standalone.get('path'),
        'entries':hp_1991_standalone.get('entries'),
        'sha256':hp_meta.get('file_sha256',{}).get('HP.Original Timeline (1991) Standalone Master Lorebook.json'),
    })
    for basename, expected_hash in hp_meta.get('file_sha256',{}).items():
        matches=[item for item in m.get('files',[]) if item.get('path','').endswith('/'+basename)]
        check(len(matches)==1, f'HP SHA-256 filename resolves uniquely: {basename}', f'{len(matches)} matches')
        if len(matches)==1:
            source_path=ROOT/matches[0]['path']
            if source_path.exists():
                check(sha(source_path)==expected_hash, f'HP Lorebook SHA-256: {basename}', f'{sha(source_path)} / {expected_hash}')

    # Dandy's World factual Story and RPG System books remain separate source assets.
    dw_meta=m.get('dandys_world_source_audit',{})
    validate_lorebook_meta("Dandy's World RPG mechanics", {
        'path':dw_meta.get('system_lorebook_path'),
        'entries':dw_meta.get('system_lorebook_entries'),
        'size_bytes':dw_meta.get('system_lorebook_size_bytes'),
        'sha256':dw_meta.get('system_lorebook_sha256'),
    })
    validate_lorebook_meta("Dandy's World factual Story", {
        'path':dw_meta.get('story_lorebook_path'),
        'entries':dw_meta.get('story_lorebook_entries'),
        'size_bytes':dw_meta.get('story_lorebook_size_bytes'),
        'sha256':dw_meta.get('story_lorebook_sha256'),
    })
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
