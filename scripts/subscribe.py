"""After committing public record changes run python3 scripts/subscribe.py from the site root."""
import json, hashlib, re, subprocess, sys
from html import escape
from pathlib import Path
from xml.etree import ElementTree as ET

def save(f,s):
    if f.exists() and f.read_text()==s: return
    if '--check' in sys.argv: raise ValueError(str(f))
    f.write_text(s)

base='https://gjf-web.github.io/Jinfu-Gu-Research/'
title='Jinfu Gu | Quantum research preprints'
feed=ET.Element('feed',xmlns='http://www.w3.org/2005/Atom')
def tag(parent,name,text=None,**kw):
    item=ET.SubElement(parent,name,**kw)
    item.text=text
    return item
tag(feed,'title',title)
tag(feed,'id',base+'atom.xml')
tag(feed,'link',rel='self',href=base+'atom.xml')
tag(feed,'link',rel='alternate',href=base)
tag(feed,'subtitle','Research questions, results and scope. Update times refer to public catalog records.')
updates={}
for line in subprocess.check_output(['git','log','--format=%cI','--name-only','--','*/record.json'],text=True).splitlines():
    if line.endswith('/record.json'): updates.setdefault(line.split('/')[0],stamp)
    elif line: stamp=line
papers=json.loads(Path('research.json').read_text())['records']
papers.sort(key=lambda p:updates[p['slug']],reverse=True)
tag(feed,'updated',updates[papers[0]['slug']])
def meta(f,t,desc,url,kind):
    s=f.read_text()
    block='<link rel="alternate" type="application/atom+xml" title="'+title+'" href="'+base+'atom.xml">\n'
    for k,v in [('type',kind),('title',t),('url',url),('description',desc),('site_name',title)]:
        block+=f'<meta property="og:{k}" content="{escape(v)}">\n'
    block+=' <meta name="twitter:card" content="summary">'
    s=re.sub('<!-- syndication -->.*?<!-- end syndication -->','',s,flags=re.S)
    assert s.count('</head>')==1
    save(f,s.replace('</head>','<!-- syndication -->'+block+'<!-- end syndication --></head>'))
for p in papers:
    s=p['slug']
    item=tag(feed,'entry')
    tag(item,'id',p['url'])
    tag(item,'title',p['title'])
    tag(item,'updated',updates[s])
    for name in p['authors']: tag(tag(item,'author'),'name',name)
    tag(item,'link',rel='alternate',href=p['url'])
    tag(item,'link',rel='enclosure',type='application/pdf',href=base+'papers/'+s+'.pdf')
    tag(item,'category',term=p['field'])
    tag(item,'summary','\n\n'.join([p['question'],p['result'],p['scope']]))
    f=Path(s)/'index.html'
    meta(f,p['title'],p['question']+' '+p['scope'],p['url'],'article')
    sums=f.parent/'SHA256SUMS'
    if sums.exists():
        val=hashlib.sha256(f.read_bytes()).hexdigest()
        save(sums,re.sub(r'(?m)^[a-f0-9]{64}(?=  '+re.escape(str(f))+r'$)',val,sums.read_text()))
ET.indent(feed)
save(Path('atom.xml'),ET.tostring(feed,encoding='unicode',xml_declaration=True)+'\n')
for sub in ['', 'questions/']:
    f=Path(sub+'index.html')
    meta(f,title if not sub else 'Quantum research questions and results','Browse research questions, theorem statements, assumptions, references and preprints.',base+sub,'website')
    s=f.read_text()
    link=f'<a href="{base}atom.xml">Subscribe (Atom)</a>'
    if link not in s: save(f,s.replace('</nav>',link+'</nav>',1))
for f in [Path('README.md'),Path('llms.txt')]:
    s=f.read_text()
    if base+'atom.xml' not in s: save(f,s.replace('\n\n',f'\n\n[Subscribe to preprints and revisions (Atom)]({base}atom.xml)\n\n',1))
