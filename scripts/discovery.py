"""Run from archive root with python3 scripts/discovery.py [--root ../root-site] [--check]."""
import argparse, hashlib, json, re
from html import escape as e
from pathlib import Path
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser()
parser.add_argument('--root', type=Path, help='optional checkout of the domain homepage')
parser.add_argument('--check', action='store_true')
args = parser.parse_args()
base = 'https://gjf-web.github.io/Jinfu-Gu-Research/'
papers = json.loads(Path('research.json').read_text())['records']
questions = {p['url']:p for p in json.loads(Path('questions/problems.json').read_text())['records']}
zh = {slug:query for slug,_,query in (s.split('\t') for s in Path('tests/queries.tsv').read_text().splitlines())}
assert {p['url'] for p in papers} == set(questions) and len(papers)==len(questions)
assert set(zh)=={p['slug'] for p in papers}
def save(f, text):
    if f.exists() and f.read_text()==text:
        return
    if args.check:
        raise ValueError('Needs update: '+str(f))
    f.parent.mkdir(exist_ok=True)
    f.write_text(text)

areas = {'Quantum information':'量子信息','Quantum many-body physics':'量子多体物理',
         'Quantum computing':'量子计算','Mathematical physics':'数学物理'}
assert set(areas)=={p['field'] for p in papers}
topics = {}
for f in sorted(Path('topics').glob('*/index.html')):
    t = f.read_text()
    topics[f.parent.name] = (re.search('<h1>(.*?)</h1>',t)[1],t)
for p in papers:
    slug, url = p['slug'], p['url']
    assert url==base+slug+'/'
    file = Path(slug)/'index.html'
    s = file.read_text()
    for mime, target in [('application/pdf','papers/'+slug+'.pdf'),('application/json',slug+'/record.json'),('application/x-bibtex',slug+'/citation.bib')]:
        assert Path(target).is_file()
        if f'type="{mime}"' not in s.split('</head>')[0]:
            s=s.replace('</head>',f'<link rel="alternate" type="{mime}" href="{base}{target}">\n</head>')
    links=[f'<a href="../topics/{k}/">{title}</a>' for k,(title,t) in topics.items() if url in t]
    assert links
    links.append(f'<a lang="zh-Hans" href="../zh/#{slug}">中文问题索引</a>')
    block='<nav id="more-topics" aria-label="Explore this subject" class="browse">'+' · '.join(links)+'</nav>'
    s=re.sub('<nav id="more-topics".*?</nav>','',s)
    assert s.count('</article>')==1
    save(file,s.replace('</article>','</article>'+block))
    sums = file.parent/'SHA256SUMS'
    if sums.exists():
        val=hashlib.sha256(file.read_bytes()).hexdigest()
        save(sums,re.sub(r'(?m)^[a-f0-9]{64}(?=  '+re.escape(str(file))+r'$)',val,sums.read_text()))
for f in map(Path,['index.html','questions/index.html','topics/index.html','papers/index.html']):
    s=f.read_text()
    if 'href="'+base+'zh/"' not in s:
        save(f,s.replace('</nav>',f'<a lang="zh-Hans" href="{base}zh/">中文问题索引</a></nav>',1))
for f in map(Path,['README.md','llms.txt']):
    s=f.read_text()
    if base+'zh/' not in s:
        save(f,s.replace('\n\n',f'\n\n[按中文问题查找论文]({base}zh/)\n\n',1))
f=Path('sitemap.xml')
s=f.read_text()
if base+'zh/' not in s:
    save(f,s.replace('</urlset>',f'  <url><loc>{base}zh/</loc></url>\n</urlset>'))

page=f'''<!doctype html>
<html lang="zh-Hans"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>量子开放问题中英对照索引 | Jinfu Gu</title>
<meta name="description" content="从中文提问或英文研究问题查找量子信息、量子多体物理、量子计算和数学物理预印本，查看原始文献、定理条件和论文全文。">
<link rel="canonical" href="{base}zh/">
<style>
*{{box-sizing:border-box}}body{{margin:auto;max-width:960px;padding:1.6rem 5% 5rem;color:#142943;background:#fcfcfa;font:1rem/1.7 system-ui,sans-serif}}
a{{color:#164fa8;text-underline-offset:.22em}}nav,form,footer{{display:flex;flex-wrap:wrap;gap:.6rem 1.2rem}}h1{{font:600 clamp(1.7rem,5vw,2.6rem)/1.3 serif;margin:1.3em 0 .3em}}
input,button{{padding:.7rem;font:inherit;border:1px solid #8798af;border-radius:.35rem}}input{{flex:1;min-width:10em}}button{{color:white;background:#164fa8;cursor:pointer}}
h2{{margin:2em 0 0;border-bottom:2px solid #142943}}article{{padding:1.1em 0;border-bottom:1px solid #d6dfe5;scroll-margin-top:1em}}article:target{{background:#edf4ff}}h3,p{{margin:0 0 .45em}}p[lang]{{font:1.1rem/1.45 Georgia,serif}}footer{{font-size:.9em}}form{{margin:1.5rem 0}}
</style></head><body id="top"><nav><a href="../notes/">八篇英文预印本</a><a href="../">Jinfu Gu · 论文库</a><a href="../questions/">英文问题索引</a><a href="../topics/">专题目录</a><a href="{base}timeline/">展示稿时间线</a><a href="../featured/">代表作</a><a href="../origins/">原题反查</a><a href="../cite/">引用</a><a href="../evidence/">版本证据</a></nav>
<main><h1>量子开放问题中英对照索引</h1><p>共 {len(papers)} 篇预印本。中文检索提示概括研究方向，精确条件与证明范围请查看论文原文。</p>
<form action="../questions/" role="search"><input aria-label="中英文关键词或问题编号" name="q" placeholder="例：量子弱掷硬币、Q08" required><button>搜索论文</button></form><nav>'''
page+=''.join(f'<a href="#area-{i}">{v}</a>' for i,v in enumerate(areas.values()))+'</nav>'
for i,(field,label) in enumerate(areas.items()):
    group=[p for p in papers if p['field']==field]
    page+=f'\n<h2 id="area-{i}">{label} · {len(group)}</h2>'
    for p in group:
        slug=p['slug']
        page+=f'''
<article id="{slug}"><h3><a href="../{slug}/">{e(zh[slug])}</a></h3>
<p lang="en">{e(questions[p['url']]['question'])}</p>
<footer><a href="../papers/{slug}.pdf">全文 PDF</a><a href="../theorems/#{slug}">主要结果</a><a href="../sources/#{slug}">文献来源</a><a href="#top">返回顶部</a></footer></article>'''
from link_previews import enrich
save(Path('zh/index.html'),enrich(page+'\n</main></body></html>\n','zh'))

if args.root:
    f=args.root/'index.html'
    s=f.read_text().replace('href="/sitemap.xml">Sitemap', 'href="/research-pages.xml">Sitemap')
    links=f'<a href="{base}zh/" lang="zh-Hans">中文问题索引</a><a href="{base}topics/">Topics</a>'
    if base+'zh/' not in s:
        s=s.replace('</nav>',links+'</nav>',1)
    for i,field in enumerate(areas):
        group=[p for p in papers if p['field']==field]
        items='\n'.join(f'<li><a href="{p["url"]}"><strong>{e(questions[p["url"]]["subject"])}</strong><span>{e(p["title"])}</span></a></li>' for p in group)
        start=f'<section id="area-{i}"><h2>{field}<span>'
        assert start in s
        s=s[:s.index(start)]+start+f'{len(group)} papers</span></h2>\n<ol>\n{items}\n</ol>\n'+s[s.index('</section>',s.index(start)):]
    save(f,s)
    f=args.root/'sitemap.xml'
    urls=[n.text for n in ET.parse(f).findall('.//{*}loc')]
    urls+= [n.text for n in ET.parse('sitemap.xml').findall('.//{*}loc') if n.text.endswith('/')]
    assert all(p['url'] in urls for p in papers)
    save(f,f.read_text().split('  <url>')[0]+''.join(f'  <url>\n    <loc>{e(u)}</loc>\n  </url>\n' for u in dict.fromkeys(urls))+'</urlset>\n')

    # Keep the original endpoints available. The host advertises a fresh HTML-only
    # feed, with page revisions distinct from the manuscripts' disclosure dates.
    host=base.split('Jinfu-Gu-Research/')[0]
    primary='research-pages.xml'
    active={p['url'] for p in papers}
    dates={entry.findtext('{*}loc'):entry.findtext('{*}lastmod') for entry in ET.parse('papers.xml').getroot()}
    assert set(dates)==active
    directory=sorted(set(urls)-active)
    assert all(u.startswith(host) and u.endswith('/') for u in directory)
    tree=ET.Element('urlset',xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
    for u in sorted(active)+directory:
        row=ET.SubElement(tree,'url')
        ET.SubElement(row,'loc').text=u
        if dates.get(u):
            ET.SubElement(row,'lastmod').text=dates[u]
    ET.indent(tree)
    save(args.root/primary,'<?xml version="1.0" encoding="UTF-8"?>\n'+ET.tostring(tree,encoding='unicode')+'\n')
    robots=args.root/'robots.txt'
    managed={'Sitemap: '+host+primary,'Sitemap: '+host+'sitemap.xml','Sitemap: '+base+'papers.xml'}
    rules=[line for line in robots.read_text().splitlines() if line not in managed]
    save(robots,'\n'.join(['Sitemap: '+host+primary,*rules])+'\n')
