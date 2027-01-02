"""Build the public reading routes from research.json after timeline.py. Python 3."""
from pathlib import Path
from html import escape as esc
from collections import defaultdict
import json,re,sys,hashlib
base='https://gjf-web.github.io/Jinfu-Gu-Research/'
def e(s):return esc(s or '')
def write(name,s):
    f=Path(name)
    if f.name == 'index.html':
        from link_previews import enrich
        s = enrich(s, f.parent.name)
    if f.exists() and f.read_text()==s:return
    if '--check' in sys.argv:raise ValueError(name)
    f.parent.mkdir(exist_ok=True)
    f.write_text(s)
def dump(x):return json.dumps(x,ensure_ascii=False,indent=2)+'\n'
papers={x['slug']:x for x in json.loads(Path('research.json').read_text())['records']}
selected={
    'Entanglement, catalysis, magic and quantum capacity':{
        'ppt-catalysis':'Two qutrits-to-two-qubits conversion passes every regularized relative-entropy PPT test yet fails under exact catalytic return, with quantitative approximate-return cost.',
        'ppt-zero-error-sdp-depth':'Establishes the optimal worst-case SDP depth Theta(d^2) for exact PPT entanglement cost, including an explicit d = 11 separation witness and an analytic family for d >= 936.',
        'magic-conversion-rigidity':'Completely resolves unit-rate pure single-qubit magic conversion rigidity under adaptive stabilizer operations without catalysis or borrowing.',
        'weak-magic-conversion':'Optimal asymptotic conversion rate from weak magic states to fixed pure qubit targets, with CS/CCZ additivity and integer staircase structure.',
        'fermionic-formation':'Determines the exact regularized Gaussian formation rate G(sigma_t) for all thermal fermion pairs 0 < t < 1 via orthogonal complex-structure compression and necessary-and-sufficient boundary conditions.',
        'equipartition-remainder':'Sharp remainder bounds and common-test constructions for quantum equipartition across all scales.',
        'non-phase-covariant-gaussian-norms':'Resolves ordinary Schatten p-to-q norms and heterogeneous tensor multiplicativity for finite-mode square non-phase-covariant bosonic Gaussian channels.',
        'cayley-zero-error-capacity-gaps':'Constructs a connected alternating-group Cayley graph separating Shannon capacity by >256x from Lovasz/Schrijver numbers, clique covers, and all-field fractional Haemers bounds simultaneously, plus all-power Las_l^+/SA_s matching pairs.'
    },
    'Quantum computing, complexity, games and algorithms':{
        'three-player-repetition':'Exponential parallel repetition for connected-support three-player entangled games in commuting-operator and finite-dimensional models.',
        'unlabelled-boson-sampling':'Unconditional polynomial-time classical weak simulation of unlabelled lossless Haar boson sampling for m >= c_0 n^2 modes.',
        'quantum-dynamic-partial-sums':'First unconditional optimal lower bound t_u + t_q = Omega(log N) for dynamic w-bit Z_{2^w} partial sums and point assignments.',
        'quantum-catalytic-logspace':'Unifies approximate catalytic restoration via the Bell-return deficit b(E) = p(E) - s(E) with a sharp dimension-free 3/2 pure-versus-worst-case factor.',
        'single-measurement-universality':'Classifies every binary two-qubit Luders projector stratum into classically simulable versus universal BQP computation.',
        'sublinear-fault-tolerant-qram':'Constructs a constant-degree O(N)-vertex synchronous protocol supporting adaptive coherent phase queries with sublinear amortized active work.',
        'block-state-recovery':'Optimal worst-case query complexity for unknown state recovery from exact block encodings via a positive spectral filter and matching hidden-set lower bound.'
    },
    'Many-body physics, tensor networks and bosonic QEC':{
        'homology-contour-infimum':'Proves a universal unrestricted integer-homology contour infimum D_* = |Z| for connected Liouville complex manifolds of complex dimension n >= 2.',
        'pepu-light-cone-undecidability':'Proves Sigma^0_2-completeness for exact, single-site approximate, and exponential Lieb-Robinson light-cone properties of fixed-bond-dimension 2D TI PEPUs.',
        'long-range-ground-state':'Self-contained deterministic MPS construction for unique gapped ground states of 1D power-law spin chains across all decay exponents 1 < alpha < infinity.',
        'loss-kerr-bosonic-qec':'Exact four-regime asymptotic phase diagram for single-mode bosonic QEC under photon loss, dephasing, and Kerr nonlinearity with two-sided log-infidelity scaling.',
        'bose-hubbard-inelastic-scattering':'Characterizes the first slow clock s = J^2 t / U of the unbounded untilted 1D Bose-Hubbard chain on an alternating {0, 3} background.',
        'deterministic-gibbs-sweeps':'Separates continuous-time and deterministic range-1 Gibbs sweep mixing on bounded-degree expanders with uniformly bounded on-site fields.',
        'critical-peps':'Sharp bond-dimension dichotomy for periodic critical PEPS under logarithmic area laws: exponential at error 1/L versus polynomial at error 1/sqrt(L).',
        'gibbs-peps-mixtures':'Negative construction showing bounded-strength square-lattice qubit Gibbs states force super-polynomial PEPS bond-dimension growth in side length.',
        'peps-heralded-recovery':'Product lower bound on local Gram matrices controlling boundary influence by site percolation for exact heralded erasure recovery in PEPS.',
        'effective-interaction-divergence':'Explicit bounded finite-range square-lattice counterexample with divergent unweighted effective-interaction norm along a sequence of temperatures tending to infinity.',
        'gkls-tur-rank-dichotomy':'Establishes a rank-weighted port-cycle dichotomy for thermodynamic uncertainty in finite-dimensional paired-jump GKLS transport, proving C_port controls dimension-independent bounds while real nearest-neighbor chains achieve Q = O_A(d^{-4/3} log d) even with C_site <= A, plus global Gibbs- and KMS-preserving nonsecular completions.',
        'long-range-influence-area-laws':'Closes the unconditional 1D rough unique-gapped-ground-state area law down to alpha = 1+ (1 < alpha <= 3/2) with stretched-exponential Schmidt tails, exact 1D degeneracy up to g_0 (poly(g_0) entropy & log rank), 2D uniformly gapped-path entropy-difference bounds down to dipolar alpha = 3, and gapless alpha > D sub-exponential influence calculus.',
        'premodular-mixed-topological-order':'Exact three-way iff classification of regular non-chiral Drinfeld-center mixed-state fixed points on the unmarked plane, separating ordinary preparation (K -> W), whole-layer recovery (core_br(W) ~= core_br(K)), and exact bounded-range independent-gate recovery (W ~= K), with unweighted four-port CP sewing, spiral-seam annular character-table transfer, and explicit trivalent D4:200/Q8:2 wall matrices.',
        'extremal-modular-gap':'Constructs explicit SL(2,Z)-invariant positive-integer Virasoro character traces achieving liminf Delta_1/c >= 13071043889/120000000000 > 1/10 (trading the BTZ twist gap via two ceil(log c) auxiliary pairs, 0.00064336 below the spinless limit 1/Lambda_V), with Takesaki completely positive crossed-vacuum Virasoro measures and unique G_4 recovery from the c = 48 three-form C.',
        'subdipolar-long-range-paths':'Upgrades uniformly gapped power-law path entropy transport to all fixed dimensions D >= 2 and the entire summable regime alpha > D on arbitrary cuts (g-free band mean <= Ca, fixed-rank pure <= C g_0 a + log g_0), halving Gong et al. 2D + 2 to alpha > D + 1 for rank-free pure states via self-contained Shannon Loomis-Whitney box isoperimetry, with D = 2 compensated growing-rank loops on (2, 5/2], D >= 3 spread obstruction, and sharp commuting bilinear phase crossover alpha_phase(D) = max{D, (D+3)/2}.'
    },
    'Tomography, metrology, self-testing and hypothesis testing':{
        'gaussian-block-threshold':'Exact copy-block threshold k* = 2m - 1 + e and optimal finite-block sample complexity Theta((m^2/eps^2)(1 + m/sqrt(k))) for energy-uniform Gaussian state tomography (no cubic term at k*), plus Theta_{m,k,eps}(log log E) subcritical scaling.',
        'finite-memory-coin-testing':'Determines exact three-level finite-memory coin-testing error Theta_p(log n / n) for both window and infinite-tail criteria across every interior coin pair.',
        'switch-self-testing':'Quantitative robust self-testing of the quantum switch normalized Choi state with purified-distance error of square-root order.',
        'four-level-estimation':'Explicit four-level, 15-parameter counterexample (C_NH / C_H >= 156000 / 30301 > 5) refuting the fourfold Holevo-vs-non-Holevo estimation bound.'
    },
    'Externally cited and third-party checked':{
        'two-copy-estimation':'Formally recognized by OpenRSI Physics Commons (PC-090531, challenge #10748) as the earliest negative resolution (13 Dec 2026).',
        'hamiltonian-learning':'Tracked by open_quantum_problems (OQP A52); 18 Dec review found Gu predates external work with no substantive proof gap.',
        'long-range-gibbs':'Credited in ylctql/long-range-thermal-mutual-information (15-16 Dec 2026) for independent flat-cut bounds and 3D radial transition.',
        'shallow-scrooge':'Explicitly cited by Kuprel/oqm-a43 (Sections 2-3, 13 Dec 2026) and noted as predating OQP issue #143.'
    }}
def page(route,title,desc,body):
    nav=''.join(f'<a href="../{r}/">{v}</a>' for r,v in [('featured','Selected papers'),('citations','External citations'),('origins','Problem sources'),('timeline','Timeline'),('evidence','Version evidence'),('cite','Cite')] if route!=r)
    write(route+'/index.html',f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{title} | Jinfu Gu</title>
<link rel="canonical" href="{base}{route}/"><meta name="description" content="{e(desc)}">
<link rel="alternate" type="application/json" href="{base}{route}.json">
<style>
*{{box-sizing:border-box}}body{{margin:auto;padding:0 5% 5rem;max-width:1040px;font:16px/1.6 system-ui;color:#172f47;background:#fbfcfd}}
nav,footer{{display:flex;flex-wrap:wrap;gap:.5rem 1.2rem;font-size:.94rem}}nav{{border-bottom:1px solid #b7c6d3;padding:1.1rem 0}}a{{color:#154f95;text-underline-offset:.2em}}
h1,h2,h3{{overflow-wrap:anywhere;line-height:1.2;text-wrap:balance}}h1{{font:normal clamp(2rem,6vw,3.65rem)/1.08 Georgia,serif;margin:1em 0 .4em}}
h2{{margin:2em 0 .65em;font-size:1.45rem}}h3{{font:normal 1.48rem/1.28 Georgia,serif;margin:.4em 0}}
article{{padding:1.35rem 0;border-top:1px solid #b7c6d3;overflow-wrap:anywhere;scroll-margin-top:1em}}
article:target,section:target{{background:#e8f2fc}}p{{margin:.5em 0}}small{{color:#46637b}}summary{{cursor:pointer;color:#164f90}}
footer,details{{margin-top:.8em}}input,select{{font:inherit;max-width:100%;padding:.6em;border:1px solid #93aabd;background:white;color:inherit}}
input{{flex:1 1 15em}}form{{display:flex;flex-wrap:wrap;gap:.5em;align-items:center;margin:1em 0}}section{{padding:.8em 0}}
</style></head><body id="top"><nav><a href="../">Jinfu Gu · Archive</a>{nav}<a href="../{route}.json">JSON</a></nav>
<main><h1>{title}</h1><p>{e(desc)}</p>{body}</main><nav><a href="#top">Back to top ↑</a><a href="../questions/">All questions</a></nav>
</body></html>
''')
def links(p):
    k=p['slug']
    a=p['identifiers'].get('arxiv')
    external=f'<a href="https://arxiv.org/abs/{e(a)}">arXiv:{e(a)}</a>' if a else ''
    return f'''<footer>{external}<a href="../{k}/">Paper</a><a href="{e(p['files'][0]['contentUrl'])}">PDF</a><a href="../{k}/citation.bib">BibTeX</a><a href="../timeline/#{k}">Public history</a><a href="../sources/#{k}">References</a></footer>'''
def limits(p):
    return ('' if p['scope']==p['result'] else '<p><b>Scope</b> · '+e(p['scope'])+'</p>')+'<p><b>Review status</b> · '+e(p['proof_status'])+'</p>'
def by(p):
    return e(', '.join(p['authors']))+' · '+e(p['edition'])
def search(filters=''):
    return f'''<form onsubmit="return false"><input id="find" type="search" aria-label="Filter entries" placeholder="Question, name, identifier or 中文关键词">{filters}<output></output></form>
<script>addEventListener('DOMContentLoaded',()=>{{
const f=document.querySelector('form'),q=f.querySelector('input'),sel=f.querySelector('select')
function run(){{let n=0
for(const a of document.querySelectorAll('article')){{
a.hidden=(sel&&sel.value&&a.dataset.kind!==sel.value)||!q.value.toLowerCase().trim().split(/\\s+/).every(t=>(a.textContent+' '+a.id+' '+(a.parentElement.querySelector('h2')?.textContent||'')).toLowerCase().includes(t))
if(!a.hidden)n++
}}for(const s of f.parentElement.querySelectorAll('section'))s.hidden=!s.querySelector('article:not([hidden])')
f.querySelector('output').textContent=n+' entries'}}
f.oninput=run;f.onchange=run;run()
}})</script>'''
body='<p lang="zh-Hans">代表作按研究方向选列，保留各稿署名、假设与核验范围。入选不代表同行评议或优先权认定。</p><p>Selection reflects subject breadth, explicit hypotheses and traceable public evidence. Results are stated by the authors. Read each review status before citing.</p>'
cards=[]
for group,works in selected.items():
    body+='<h2>'+group+'</h2>'
    for k,why in works.items():
        p=papers[k]
        cards.append(dict(group=group,reason=why,**{a:p[a] for a in ['slug','title','authors','url','question','result','scope','proof_status','identifiers','display_history','lean_url','verification_url','verification_sha256'] if a in p}))
        body+=f'''<article id="{k}"><small lang="zh-Hans">{e(p['topic_zh'])}</small><h3><a href="../{k}/">{e(p['title'])}</a></h3>
<small>{by(p)}</small><p><b>{e(p['question'])}</b></p><p>{e(why)}</p>
<details><summary>Result, scope and verification</summary><p>{e(p['result'])}</p>{limits(p)}</details>{links(p)}</article>'''
write('featured.json',dump({'selection':'Editorial reading list. No ranking or priority claim.','records':cards}))
page('featured','Selected papers',f'{len(cards)} flagship and externally cited entry points across entanglement, quantum computing, many-body physics, tensor networks, bosonic QEC and tomography.',body)
body='''<p lang="zh-Hans">引用具体成果时请使用该篇的 BibTeX，保留原作者顺序。只有使用整个目录时才引用数据集。</p>
<h2>Research catalogue</h2><p>Jinfu Gu, <i>Jinfu Gu Research: Quantum Problems and Preprint Catalogue</i>. GitHub. Include your access date or a commit permalink.</p>
<footer><a href="../CITATION.cff">CITATION.cff</a><a href="../catalogue.bib">Catalogue BibTeX</a><a href="../archive.bib">All paper citations</a></footer>
<h2>Individual preprints</h2><p>Use the byline and version for the specific result. For an earlier version, follow the public history to its snapshot.</p>'''+search()
refs=[]
for k,p in papers.items():
    refs.append({a:p[a] for a in ('slug','title','authors','edition','url','bibtex_url','identifiers')})
    extra=p['identifiers']['doi']
    doi=f' · <a href="https://doi.org/{e(extra)}">{e(extra)}</a>' if extra else ''
    body+=f'''<article id="{k}"><small>{e(p['topic'])} · {e(p['topic_zh'])}</small><h3>{e(p['title'])}</h3><p>{by(p)}{doi}</p><p>{e(p['question'])}</p>{links(p)}</article>'''
write('catalogue.bib',r'''@misc{GuQuantumCatalogue,
  author = {Gu, Jinfu},
  title = {{Jinfu Gu Research: Quantum Problems and Preprint Catalogue}},
  howpublished = {GitHub dataset},
  url = {https://gjf-web.github.io/Jinfu-Gu-Research/}
}
''')
write('cite.json',dump({'catalogue':base+'CITATION.cff','records':refs}))
page('cite','How to cite','Choose the catalogue citation or the citation of a specific preprint.',body)

def source_key(url):
    arxiv=re.search(r'arxiv\.org/(?:abs|html|pdf)/(\d{4}\.\d+)',url)
    return 'arXiv:'+arxiv[1] if arxiv else url.rstrip('/')
def kind(role):
    if role in ('Original question','Original problem','Problem entry'):return 'direct'
    if role in ('Rubin · Question 10.9','Rubin · Question 10.3','Conjecture 5.1','Fixed-angle conjecture','Large-loop conjecture'):return 'locator'
    return 'context'
labels={'direct':'Problem entry','locator':'Named question or conjecture','context':'Literature and context'}
groups=defaultdict(list)
for k,p in papers.items():
    assert p['sources'],k
    for s in p['sources']:
        groups[source_key(s['url'])].append(dict(source=s,kind=kind(s.get('role') or s.get('relation') or ''),**{
            a:p[a] for a in ('slug','topic','topic_zh','question','formulation','title','authors','url','result','scope','proof_status','display_history')}))
body='''<p lang="zh-Hans">按原题编号、猜想或文献反查展示稿。背景文献只说明研究关联。问题表述来自展示目录，原文和适用条件请核对所链接的来源。</p>
<p>Search by problem code (OQP A52, PO5, Q50, Quantum 100), subject or source. Questions are catalogue formulations. Related literature alone does not establish the origin of a question or priority. Dates refer to the display archive.</p>'''
rows=[]
for key,entries in groups.items():
    entries.sort(key=lambda x:list(labels).index(x['kind']))
    rows.append(dict(key=key,anchor='ref-'+hashlib.sha256(key.encode()).hexdigest()[:16],matches=entries))
rows.sort(key=lambda r:(list(labels).index(r['matches'][0]['kind']),r['key']))
body+=search('<select aria-label="Relationship"><option value="">All relationships</option>'+''.join(f'<option value="{a}">{b}</option>' for a,b in labels.items())+'</select>')
for r in rows:
    s=r['matches'][0]['source']
    body+=f'''<section id="{r['anchor']}"><h2><a href="{e(s['url'])}">{e(s.get('title') or s.get('label') or s.get('identifier') or s.get('id') or r['key'])}</a></h2>'''
    for x in r['matches']:
        p=papers[x['slug']]
        s=x['source']
        d=x['display_history']
        codes=' · '.join(w for w in p['search_terms'] if re.match('QSP-',w,re.I))
        body+=f'''<article data-kind="{x['kind']}"><small>{e(labels[x['kind']])} · <a href="{e(s['url'])}">{e(s.get('identifier') or s.get('id') or s['url'])}</a> · {e(s.get('role') or s.get('relation') or '')}</small>
<p>{e(p['topic'])} · {e(p['topic_zh'])} {e(codes)}</p><h3>{e(p['question'])}</h3>
<p>→ <a href="../{p['slug']}/">{e(p['title'])}</a></p><small>{by(p)}</small>
<p>{e(p['result'])}</p><details><summary>Formulation, scope and review status</summary><p>{e(p['formulation'])}</p>{limits(p)}</details>
<p><small>First display {d['first_display'][:10]} · Latest display update {d['latest_display_update'][:10]}</small></p>{links(p)}</article>'''
    body+='</section>'
write('origins.json',dump({'relationships':labels,'sources':rows}))
page('origins','Find papers by source',f'{len(groups)} sources · {sum(map(len,groups.values()))} links to {len(papers)} preprints.',body)
