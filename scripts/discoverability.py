"""Refresh search snippets, question labels and version provenance without editing PDFs."""
import json, re, hashlib, sys
from html import escape as e
from pathlib import Path as P
import subprocess

def save(path, text):
    if path.exists() and path.read_text()==text:return
    if '--check' in sys.argv:raise ValueError(path)
    path.write_text(text)

def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()

specific={
'critical-peps':('PEPS approximation under logarithmic area laws','For a periodic critical model in dimension at least two, global error 1/L needs exponential bond dimension. Error 1/√L permits polynomial dimension.'),
'laughlin-torus-gap':('Laughlin gap on the infinite cylinder and rectangular tori','A continuity estimate and a one-sector test on the infinite cylinder. The uniform gap at intermediate circumferences remains open.'),
'gaussian-tomography':('Single-copy Gaussian tomography without an energy bound','Even for two bosonic modes, single-copy measurements with feedback cannot uniformly learn full-rank centred states at trace distance 1/32 without an energy bound.'),
'quantum-code-distance':('Relative distance of exact binary quantum codes','The preprint bounds limiting relative distance below 0.316985 for exact binary codes of dimension at least two, including nonstabilizer codes.'),
'two-copy-estimation':('Quantum estimation with a one-copy gap and two-copy equality','An eight-dimensional two-parameter model exhibits a strict one-copy gap and two-copy equality at the maximally mixed state for the same cost matrix.'),
'singular-controls':('Long-time quantum control landscapes and singular controls','Can singular controls create suboptimal local maxima at late times? This preprint proposes a local openness argument for generic single-control systems.'),
'hamiltonian-learning':('Learning local Hamiltonians at two long evolution times','Two fixed forward evolution times suffice for simultaneous coefficient estimation in a known bounded-incidence Pauli dictionary.'),
'binary-triangle-ball':('Quantum nonlocality around the noisy W distribution','At visibility 1249/2000, a total variation ball of radius 5 × 10⁻⁷ admits quantum realizations and excludes independent classical sources.'),
'qutrit-thermal-operations':('Exact finite-bath realization of qutrit thermal channels','How can resonant collisions match populations and coherences at a prescribed time with distinct positive gaps, positive rates and finite positive temperature?')}
catalog=json.loads(P('research.json').read_text())['records']
questions={x['url']:x for x in json.loads(P('questions/problems.json').read_text())['records']}
origins={}
for group in json.loads(P('origins.json').read_text())['sources']:
    for x in group['matches']:
        if (x['source'].get('identifier') or '').startswith(('OQP ','QIQCOP ')):
            origins[x['slug']]='../origins/#'+group['anchor']
index=[]
for p in catalog:
    k=p['slug']
    q=questions[p['url']]
    labels=[]
    for s in p['sources']:
        ident=s.get('identifier') or ''
        if ident.startswith('OQP '):
            labels.append(('Related to ' if 'Related' in s['role'] else '')+ident)
        elif ident.startswith('QIQCOP '):
            pc=re.search(r'PC-\d+',s['title'])
            labels.append('QIQCOP '+(pc[0] if pc else ident.split()[1]))
    m=re.match(r'Q50 #\d+|Quantum 100 · Q\d+',p['topic'])
    if m:labels.append(m[0])
    labels=list(dict.fromkeys(labels))
    short=' · '.join(labels)
    heading,desc=specific.get(k,(p['title'],q['question']))
    if k not in specific:
        first=re.split(r'(?<=[.!?])\s+(?=[A-Z0-9])',p['result'])[0]
        if len(desc)+len(first)<175 and len(first)>15:
            desc+=' '+first
        elif len(q['subject'])+len(desc)<175 and q['subject'].lower() not in desc.lower():
            desc=q['subject'].rstrip('.')+'. '+desc
    if not short and heading==p['title'] and len(heading)>88 and 32<len(q['subject'])<82 and not q.get('edition_note'):
        heading=q['subject']
    title=(short+' · ' if short else '')+heading
    if len(title)<65:title+=' | Jinfu Gu' if len(p['authors'])==1 else ' | Joint preprint'
    f=P(k)/'index.html'
    html=f.read_text()
    html,count=re.subn('<title>.*?</title>',lambda _:f'<title>{e(title)}</title>',html,count=1)
    assert count
    html,count=re.subn(r'<meta name="description" content="[^"]*"\s*/?>',lambda _:f'<meta name="description" content="{e(desc)}">',html,count=1)
    assert count,k
    html=re.sub('<!-- cite identity -->.*?<!-- /cite identity -->','',html,flags=re.S)
    aid=p['identifiers']['arxiv']
    ref=f'<a href="https://arxiv.org/abs/{aid}">arXiv:{aid}</a>' if aid else 'Repository preprint'
    route=origins.get(k,'../questions/#'+k)
    origin=f' · <a href="{route}">{e(short)}</a>' if short else ''
    block=f'<!-- cite identity --><aside style="margin:1rem 0;padding:.8rem 1rem;border-left:3px solid #357694;overflow-wrap:anywhere"><strong>This preprint</strong> · {ref}{origin} · <a href="../cite/#{k}">Cite this version</a> · <a href="../timeline/#{k}">Display history</a><br><small>Identifiers in the references belong to the cited works.</small></aside><!-- /cite identity -->'
    if k=='laughlin-torus-gap':
        block=block.replace('</aside>', '<br><small>External citation · <a href="https://hexagonmath.org/2612.06458v1">Dave Goel, Hexagon v1, reference [9]</a> cites <a href="../papers/laughlin-torus-gap-integrated-20261217-v11.pdf">revision 11 (17 December 2026)</a>. The contributor reports mixed human and AI authorship and no human verification.</small></aside>')
    marker=re.search(r'<div class="links"|<h2[^>]*id="abstract"|<h2[^>]*id="sources"',html)
    assert marker,k
    html=html[:marker.start()]+block+html[marker.start():]
    save(f,html)
    sums=f.parent/'SHA256SUMS'
    if sums.exists():save(sums,re.sub(r'(?m)^[a-f0-9]{64}(?=  '+re.escape(str(f))+r'$)',digest(f),sums.read_text()))
    index.append(dict(slug=k,url=p['url'],title=p['title'],problem_labels=labels,preprint_arxiv=aid,question=q['question'],first_display=p['display_history']['first_display'],history=p['display_history']['events_json'],evidence=p['url'].rsplit(k+'/',1)[0]+'evidence/'+k+'.zip',page_sha256=digest(f)))
save(P('public-versions.json'),json.dumps(index,indent=2,ensure_ascii=False)+'\n')
print(len(index),'pages,',sum(bool(x['problem_labels']) for x in index),'labelled papers')


# Pin the comparison to the actual published commit even if a mutable tag moves.
rev='7d43421b187f4221f5edbac4ebdc3d2b6f19f533'
manifest = rev+':evidence/manifest.json'
if subprocess.run(['git','cat-file','-e',manifest],stderr=subprocess.DEVNULL).returncode:
    # A depth-one checkout lacks the historical object. Verify the same digest below.
    from urllib.request import urlopen
    with urlopen(f'https://raw.githubusercontent.com/gjf-web/Jinfu-Gu-Research/{rev}/evidence/manifest.json',timeout=30) as response:
        raw=response.read()
else:
    raw=subprocess.check_output(['git','show',manifest])
assert hashlib.sha256(raw).hexdigest()=='325b38f0568ade91e55b4ce3dfdb1a66261adf3e10f479a6305c9add0ea34fb9'
old={x['slug']:x for x in json.loads(raw)}
new={x['slug']:x for x in json.loads(P('evidence/manifest.json').read_text())}
changes=[]
for k in sorted(old.keys()|new.keys()):
    before=old.get(k,{})
    after=new.get(k,{})
    if before and not after:
        # Keep the removal auditable without republishing withdrawn download URLs.
        changes.append(dict(slug=k, removed=True, prior_bundle_sha256=before['bundle_sha256']))
        continue
    if before!=after:
        changes.append(dict(slug=k,changed_fields=sorted(a for a in set(before)|set(after) if before.get(a)!=after.get(a)),before=before,after=after))
save(P('evidence/release-diff.json'),json.dumps(dict(baseline=rev,baseline_release='evidence-2026-12-28',baseline_manifest_sha256=hashlib.sha256(raw).hexdigest(),current_manifest_sha256=digest(P('evidence/manifest.json')),changes=changes),indent=2,ensure_ascii=False)+'\n')
