"""After publishing the manuscripts, fetch origin/main and run from the archive root.
python3 scripts/timeline.py [--check]  (requires beautifulsoup4 and full Git history)
Only public first-parent snapshots count. Metadata and navigation edits are excluded.
"""
from pathlib import Path
import subprocess as sp, re, json, hashlib, sys
from datetime import datetime, timezone, timedelta
from html import escape as e
from bs4 import BeautifulSoup

P=Path
def git(*args):return sp.check_output(['git',*args])
def save(f,s):
    if f.exists() and f.read_text()==s:return
    if '--check' in sys.argv:raise ValueError(str(f))
    f.parent.mkdir(exist_ok=True)
    f.write_text(s)
def dump(o):return json.dumps(o,ensure_ascii=False,indent=2)+'\n'
base='https://gjf-web.github.io/Jinfu-Gu-Research/'
repo='https://github.com/gjf-web/Jinfu-Gu-Research/'
assert git('rev-parse','--is-shallow-repository').strip()==b'false'
assert 'gjf-web/Jinfu-Gu-Research' in git('remote','get-url','origin').decode()
catalog=json.loads(P('research.json').read_text())
papers={p['slug']:p for p in catalog['records']}
# Retain historical records after removal from the live catalogue.
archived={k:json.loads(P(k,'record.json').read_text()) for k in ['cluster-fidelity-gap', 'dephased-bell-squashing', 'hidden-spectrum-stability', 'cubic-octagon', 'partial-search', 'purification-order', 'qutrit-propagators', 'rank-five-collisions', 'repeater-multiplexing']}
assert not papers.keys() & archived.keys()
papers.update(archived)
notes={str(f.parent):BeautifulSoup(f.read_text(),'html.parser').h1.get_text(strip=True) for f in P('notes').glob('*/index.html')}
events={k:[] for k in [*papers,*notes]}
pages={k+'/index.html':k for k in events}
front={};old={};seen=set();summaries={}
tz=timezone(timedelta(hours=8))
# Preserve display dates without publishing links to withdrawn editions.
withdrawn = {
    ('bose-static-sources', '5d0399ccdd406b00a125549523b8cbfe3ae3339a'),
    ('notes/bose-temperature', '5ea5c3aa13cd42fffe417510341da7224a13d91e'),
}
def note_body(html):
    # Removing a link to a withdrawn note does not create a new edition.
    html=re.sub(r'<p><a href="[^"]*/5ea5c3aa13cd42fffe417510341da7224a13d91e/notes/bose-temperature/index.html">Earlier snapshot</a></p>', '', html)
    return re.sub(r'<!-- display dates -->.*?<!-- end dates -->','',html,flags=re.S).strip()
def owner(path):
    if path.startswith('notes/'):return str(P(path).parent)
    stem=P(path).stem
    keys=[k for k in papers if stem==k or stem.startswith(k+'-')]
    assert len(keys)==1,path
    return keys[0]
for line in git('log','--reverse','--first-parent','--format=%H %cI','origin/main').decode().splitlines():
    h,stamp=line.split()
    date=datetime.fromisoformat(stamp).astimezone(tz).isoformat()
    tree={}
    # Skip withdrawn papers even when replaying an older public snapshot.
    for row in git('ls-tree','-r',h).decode().splitlines():
        info,path=row.split('\t',1)
        if any(path == f'papers/{w}.pdf' or path.startswith(f'papers/{w}-') for w in ('anderson-interior','three-qubit-entanglement','squashed-entanglement','scrooge-heredity','weak-coin-flipping','polya-near-disk','coulomb-overlap-low-energy-bands','distinct-energy-gaps-passive-memory','sublogarithmic-non-solvable-afdlu','stationary-rejection-bounds','comb-clocks-peps-cost','heralded-loss')):
            continue
        if path in pages or path=='research.json' or (path.startswith(('notes/','papers/')) and path.endswith('.pdf')):
            tree[path]=info.split()[-1]
    def content(path):return git('cat-file','blob',tree[path])
    if tree.get('research.json')!=old.get('research.json'):
        summaries={p['slug']:p for p in json.loads(content('research.json'))['records']}
    changed={};pdfs={}
    for path,oid in tree.items():
        if old.get(path)==oid:continue
        if path.endswith('.pdf'):
            pdfs.setdefault(owner(path),[]).append(path)
        if path in pages:
            k=pages[path];raw=content(path).decode()
            if k in notes:
                if path not in old or note_body(raw)!=note_body(git('cat-file','blob',old[path]).decode()):
                    changed[k]=base+path[:-10]
            else:
                tag=re.search(r'<meta [^>]*name="citation_pdf_url"[^>]*>',raw)
                if tag:
                    meta=BeautifulSoup(tag[0],'html.parser').meta
                    url=meta['content']
                    # A colocated mirror is metadata, not a new manuscript edition.
                    if url==base+k+'/paper.pdf' and meta.get('data-edition-url'):
                        url=meta['data-edition-url']
                    if url!=front.get(k):changed[k]=url
    for k,paths in pdfs.items():
        if k not in front and k not in changed and 'papers/'+k+'.pdf' in paths:
            changed[k]=base+'papers/'+k+'.pdf'
    front.update(changed)
    for k in sorted(set(changed)|set(pdfs)):
        main=front.get(k,'')
        paths=sorted(pdfs.get(k,[]))
        active=main.removeprefix(base)
        primary=k in changed or active in paths
        if not paths and not primary:continue
        page=k+'/index.html'
        doc=BeautifulSoup(content(page).decode() if page in tree else '', 'html.parser')
        if page not in tree:page=paths[0]
        item={'time':date,'commit':repo+'commit/'+h,'snapshot':repo+'blob/'+h+'/'+page,
              'type':'first_display' if not events[k] else 'edition_update' if primary else 'companion_update',
              'title':doc.h1.get_text(' ',strip=True) if doc.h1 else P(page).name,'files':[]}
        if primary and k in papers:
            item['selected_pdf']=main
            rec=summaries.get(k,{})
            if rec.get('files') and rec['files'][0].get('contentUrl')==main and rec.get('result'):
                item['summary_at_display']=rec['result']
            elif doc.select_one('h2.question + p'):
                item['summary_at_display']=doc.select_one('h2.question + p').get_text(' ',strip=True)
        for path in paths:
            label=next((a.get_text(' ',strip=True) for a in doc.select('a[href]') if a['href'].endswith(P(path).name) and len(a.get_text(strip=True))>18),None)
            file={'path':path,'role':'main' if path==active or k in notes else 'companion' if path not in old else 'archived_pdf_update',
                  'sha256':hashlib.sha256(content(path)).hexdigest(),'pdf':repo+'blob/'+h+'/'+path}
            if label and file['role']=='companion':file['label']=label
            item['files'].append(file)
            seen.add(path)
        events[k].append(item)
    old=tree
assert all(events.values())
assert all(front[k]==p['files'][0]['contentUrl'] for k,p in papers.items())
assert all(path in seen for path in tree if path.endswith('.pdf'))
from collections import Counter
print(len(papers),len(notes),len(seen),Counter(i['type'] for v in events.values() for i in v))
print('No summary',[(k,i['time'][:10]) for k in papers for i in events[k] if i['type']!='companion_update' and not i.get('summary_at_display')][:12])

evidence=json.loads(P('deployments.json').read_text())
def attach(x):
    commit=x['commit'].split('/')[-1]
    target=evidence['later_snapshot'].get(commit,commit)
    proof=evidence['deployments'].get(target)
    if not proof:
        x['pages']={'match':'unverified'}
        return
    if target!=commit:
        git('merge-base','--is-ancestor',commit,target)
        if not x['files']:
            path=x['snapshot'].split(commit+'/',1)[1]
            assert path.startswith('notes/')
            assert note_body(git('show',commit+':'+path).decode())==note_body(git('show',target+':'+path).decode())
        for file in x['files']:
            assert hashlib.sha256(git('show',target+':'+file['path'])).hexdigest()==file['sha256']
    assert proof['deployed_commit']==target
    x['pages']={'match':'same_commit' if target==commit else 'later_same_pdf' if x['files'] else 'later_same_note_body',**proof}
policy=('Event times are committer timestamps on the public display repository main branch, UTC+08:00. '
        'They describe archive editions and companions. They do not establish discovery dates, '
        'proof validity or priority. Pages times separately record GitHub deployment success. A later deployment with identical PDF bytes or unchanged note body (excluding display dates) is labelled explicitly.')
labels={'first_display':'First display','edition_update':'Display edition updated',
        'companion_update':'Companion added or revised','editorial_update':'Editorial revision',
        'external_edition':'Selected arXiv edition changed'}
def stamp(t):
    return f'<time datetime="{t}">{t[:10]} {t[11:19]}</time>'
def insert(s,anchor,block):
    s=note_body(s)+'\n' if '<!-- display dates -->' in s else s
    assert anchor in s
    return s.replace(anchor,'<!-- display dates -->'+block+'<!-- end dates -->'+anchor,1)
def link(f):
    s=f.read_text()
    if base+'timeline/' not in s:
        save(f,s.replace('\n\n','\n\n[Public edition timeline · 展示稿时间线]('+base+'timeline/) · [Timeline JSON]('+base+'timeline.json)\n\n',1))
def row(k):
    hist=events[k]
    for i,x in enumerate(hist):
        if (k,x['commit'].rsplit('/',1)[-1]) in withdrawn:
            hist[i]=dict(time=x['time'], type=x['type'], withdrawn=True, files=[])
            continue
        attach(x)
        if x['type']=='edition_update':
            if x.get('selected_pdf','').startswith('https://arxiv.org/'):
                x['type']='external_edition'
            elif x['commit'].split('/')[-1].startswith('f9c5922'):
                x['type']='editorial_update'
                x['revision_note']=papers[k]['history']['revision_note']
        if k=='singular-controls' and x['commit'].split('/')[-1].startswith('2d5656a'):
            x['revision_note']='This edition presents an alternative proof of long-time openness in Sections 2–6 and adds the straight-line ascent argument in Sections 7–10.'
    data={'first_display':hist[0]['time'],'latest_display_update':hist[-1]['time'],
          'current_edition_since':next(x['time'] for x in reversed(hist) if x['type']!='companion_update'),
          'timeline':base+'timeline/#'+k,'events':hist}
    if k in papers:
        p=papers[k]
        p['display_history']={key:v for key,v in data.items() if key!='events'}
        p['display_history']['events_json']=p['url']+'display-history.json'
        data.update(slug=k,title=p['title'],question=p['question'],url=p['url'])
        save(P(k)/'record.json',dump(p))
    else:
        data.update(slug=k,title=notes[k],url=base+k+'/')
    save(P(k)/'display-history.json',dump({'date_basis':policy,**data}))
    f=P(k)/'index.html'
    s=f.read_text().replace('Sections 2–6 present the alternative proof consolidated on 10 December.',
        'Sections 2–6 present the alternative proof in the 27 December edition.')
    block=f'''<section id="display-history" style="margin:1.5em 0;line-height:1.6;overflow-wrap:anywhere"><h2>Public edition history</h2>
<p>First displayed {stamp(data['first_display'])} · Current edition {stamp(data['current_edition_since'])} (UTC+8).</p>'''
    if data['latest_display_update']!=data['current_edition_since'] and not hist[-1].get('withdrawn'):
        block+=f'<p>Latest companion update {stamp(data["latest_display_update"])} (UTC+8).</p>'
    block+=f'<a href="{data["timeline"]}">View all public versions and evidence ({len(hist)})</a> · <a href="display-history.json">History JSON</a></section>'
    save(f,insert(s,'</article>' if k in papers else '</body>',block))
    sums=f.parent/'SHA256SUMS'
    if sums.exists():
        text=sums.read_text()
        for file in (f,f.parent/'record.json'):
            sha=hashlib.sha256(file.read_bytes()).hexdigest()
            text=re.sub(r'(?m)^[a-f0-9]{64}(?=  '+re.escape(str(file))+r'$)',sha,text)
        save(sums,text)
    return data
items=[row(k) for k in events]
items.sort(key=lambda p:p['latest_display_update'],reverse=True)
save(P('research.json'),dump(catalog))
save(P('timeline.json'),dump({'date_basis':policy,'papers':[x for x in items if x['slug'] in papers],
                              'notes_and_review':[x for x in items if x['slug'] in notes]}))
html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Public edition timeline | Jinfu Gu</title>
<meta name="description" content="Public preprint releases, version-specific results, companions, archived PDFs and evidence from the Jinfu Gu research archive.">
<link rel="canonical" href="{base}timeline/"><link rel="alternate" type="application/json" href="../timeline.json">
<style>body{{font:16px/1.6 system-ui;color:#162e48;margin:2rem auto;max-width:900px;padding:0 5%;background:#fbfcfe}}
a{{color:#1554a1;text-underline-offset:.2em}}article{{border-top:1px solid #b8c7d2;padding:1em 0;overflow-wrap:anywhere}}
article:target{{background:#edf5ff}}h1,h2,h3{{line-height:1.25}}h1{{font-size:clamp(2rem,6vw,3.1rem)}}
time{{font-variant-numeric:tabular-nums}}li{{margin:.8em 0}}p{{margin:.5em 0}}ol{{padding-left:1.5em}}
summary{{cursor:pointer;color:#1554a1}}input{{font:inherit;padding:.65em;width:100%;box-sizing:border-box}}small{{color:#475d70}}</style></head>
<body id="top"><nav><a href="../">Papers</a> · <a href="../questions/">Questions</a> · <a href="#notes">Notes and review</a> · <a href="../timeline.json">JSON</a> · <a href="../origins/">Problem sources</a> · <a href="../featured/">Selected papers</a></nav>
<h1>Public edition timeline</h1><p lang="zh-Hans">展示稿时间线按最近更新排序。时间取自公开展示仓库的提交记录，采用北京时间。各版结果以对应的历史快照为准。部署成功时间来自 GitHub Pages。后续部署的同一 PDF 或相同札记正文单独标注，不能据此推断更早的上线时间。</p>
<p>{policy}</p><input type="search" aria-label="Filter public editions" placeholder="Filter by topic, question, ID or date" oninput="for(let a of document.querySelectorAll('article'))a.hidden=!a.textContent.toLowerCase().includes(this.value.toLowerCase())">
'''
for group,title in [(papers,'Preprints'),(notes,'Notes and review manuscript')]:
    html+=f'<h2 id="{"notes" if group is notes else "papers"}">{title} · {len(group)}</h2>'
    for p in items:
        k=p['slug']
        if k not in group:continue
        html+=f'\n<article id="{k}"><h3><a href="{p["url"]}">{e(p["title"])}</a></h3>'
        if k in archived:html+='<strong>Historical record · excluded from the current catalogue</strong>'
        if k in papers:
            x=papers[k]
            ids=[s.get('identifier') for s in x['sources'] if isinstance(s,dict) and s.get('identifier','') and s['identifier'].startswith(('OQP','QIQCOP'))]
            html+=f'<small>{e(" · ".join([x["topic_zh"],x["topic"],*ids]))}</small><p>{e(p["question"])}</p>'
        html+=f'<p>First display <b>{p["first_display"][:10]}</b> · Last update <b>{p["latest_display_update"][:10]}</b> · <a href="../{k}/display-history.json">JSON</a></p><ol>'
        for x in p['events']:
            if x.get('withdrawn'):
                html+=f'<li>{stamp(x["time"])} · Withdrawn</li>'
                continue
            html+=f'<li>{stamp(x["time"])} · <b>{labels[x["type"]]}</b> · <a href="{x["commit"]}">Commit</a> · <a href="{x["snapshot"]}">Snapshot</a>'
            evidence_item=x['pages']
            if evidence_item['match']!='unverified':
                tag='Pages deployment' if evidence_item['match']=='same_commit' else 'Later deployment · identical PDF' if evidence_item['match']=='later_same_pdf' else 'Later deployment · unchanged note body'
                html+=f'<p><small>{tag} · {stamp(evidence_item["success_at"])} · <a href="{evidence_item["log"]}">Build log</a> · <a href="{evidence_item["statuses"]}">GitHub status</a></small></p>'
            else:html+='<p>Deployment unverified</p>'
            if x.get('revision_note'):html+='<p>'+e(x['revision_note'])+'</p>'
            if x.get('summary_at_display'):
                html+=f'<details><summary>{e(x["title"])}</summary><p>{e(x["summary_at_display"])}</p></details>'
            if x.get('selected_pdf','').startswith('https://arxiv.org/'):
                html+=f'<p><a href="{x["selected_pdf"]}">arXiv {x["selected_pdf"].split("/")[-1]}</a></p>'
            for f in x['files']:
                html+=f'<p><a href="{f["pdf"]}">{e(f.get("label",P(f["path"]).name))}</a></p>'
            html+='</li>'
        html+='</ol><a href="#top">Back to top ↑</a></article>'
save(P('timeline/index.html'),html+'</body></html>\n')
for file in ['README.md','llms.txt','QUESTIONS.md']:link(P(file))
for file in ['index.html','questions/index.html','zh/index.html']:
    f=P(file);s=f.read_text()
    if base+'timeline/"' not in s:
        s=s.replace('</nav>',f'<a href="{base}timeline/">{"展示稿时间线" if file.startswith("zh") else "Timeline"}</a></nav>',1)
    if file=='questions/index.html':
        for p in catalog['records']:
            k=p['slug'];x=p['display_history']
            pos=s.index('id="'+k+'"')
            end=s.index('</h2>',pos)+5
            block=f'<small><a href="../timeline/#{k}">First display {x["first_display"][:10]} · Last update {x["latest_display_update"][:10]}</a></small>'
            s=s[:end]+block+re.sub(r'^<small><a href="\.\./timeline/.*?</small>','',s[end:])
    save(f,s)
f=P('sitemap.xml');s=f.read_text()
if base+'timeline/' not in s:save(f,s.replace('</urlset>',f'  <url><loc>{base}timeline/</loc></url>\n</urlset>'))

f=P('questions/problems.json')
questions=json.loads(f.read_text())
by_url={p['url']:p['display_history'] for p in papers.values()}
for q in questions['records']:
    q['display_history']=by_url[q['url']]
save(f,dump(questions))
