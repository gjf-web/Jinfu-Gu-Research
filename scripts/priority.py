"""Render public evidence and verify the pinned display PDFs against Git history."""
from pathlib import Path
from html import escape as e
import hashlib, json, subprocess, sys

root = Path("priority")
data = json.loads((root/"records.json").read_text())
papers = {x["slug"]: x for x in json.loads(Path("research.json").read_text())["records"]}
base = "https://gjf-web.github.io/Jinfu-Gu-Research/"
def link(url, text):
    return f'<a href="{e(url)}">{e(text)}</a>'

page = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Result chronology and external citations | Jinfu Gu</title>
<meta name="description" content="Version-specific evidence for five quantum research results and an external citation of the A43 boundary arguments.">
<link rel="canonical" href="https://gjf-web.github.io/Jinfu-Gu-Research/priority/">
<link rel="alternate" type="application/json" href="records.json">
<style>
body{font:17px/1.65 system-ui;color:#192e42;max-width:49rem;padding:2rem 5%;margin:auto}
h1,h2{font:2.2rem/1.18 Georgia,serif}h2{font-size:1.65rem}a{color:#145781;text-underline-offset:.16em}
nav,footer{display:flex;flex-wrap:wrap;gap:.45rem 1.4rem}section{border-top:1px solid #c1d0dd;margin:2em 0;padding:1em 0}
section:target{border-top:4px solid #05705d}small,time{color:#156555;font-weight:600}
aside{padding:.8rem 1rem;background:#eef6f5}code{overflow-wrap:anywhere;font-size:.85em}
</style></head><body><nav><a href="../">Papers</a><a href="../timeline/">Edition timeline</a>
<a href="../evidence/">Evidence bundles</a><a href="records.json">JSON</a></nav>
<main><h1>Result chronology and external citations</h1>
<p>Five comparisons identify the precise claim in each dated manuscript. The final entry documents an external citation. All times are UTC+8.</p>
<p lang="zh-Hans">五项成果按具体结论列出展示稿与作者署名的 arXiv 记录。A43 单列外部引用。时间均为北京时间。</p>
<p>Each display date links to a successful GitHub Pages deployment. The arXiv submission record is separate evidence of authorship and timing. These comparisons cover the cited versions only. They do not certify proofs or establish worldwide priority.</p><ol>"""
for item in data["records"]:
    page += '<li>'+link('#'+item['slug'], item['subject'])+'</li>'
page += '</ol>'
for item in data['records']:
    key = item['slug']
    p = papers[key]
    assert p['authors'] == item['authors']
    event = json.loads(Path(key, 'display-history.json').read_text())['events'][0]
    assert event['pages']['success_at'] == item['pages_success']
    assert event['pages']['log'] == item['deployment']
    rev, path = item['first_display_pdf'].split('/blob/')[1].split('/',1)
    pdf = subprocess.check_output(['git','show',rev+':'+path])
    assert hashlib.sha256(pdf).hexdigest() == item['sha256'] == next(f['sha256'] for f in event['files'] if f['role']=='main')
    label = 'External citation · 外部引用' if item['kind']=='external_citation' else 'Result chronology · 公开时间'
    page += f"""<section id="{key}"><small>{label}</small><h2>{e(item['subject'])}</h2>
<p>{link(p['url'],item['first_display_title'])}<br>{e(', '.join(p['authors']))}</p>
<time datetime="{item['pages_success']}">{link(item['deployment'],item['pages_success'][:19].replace('T',' '))}</time>
 · {link(item['first_display_pdf'],'First display PDF')} · {link('../timeline/#'+key,'Version history')}
<p>{e(item['scope'])}</p>"""
    if 'author_arxiv' in item:
        x = item['author_arxiv']
        assert x['id'] == p['identifiers']['arxiv']
        page += f"""<aside><strong>Joint author record · {link(x['url'],'arXiv:'+x['id'])}</strong><br>
Submitted {x['submitted'][:19].replace('T',' ')} UTC+8<br>{e(x['scope'])}</aside>"""
    page += '<p>'+e(item['comparison'])+'</p><p>'+' · '.join(link(r['url'],r['label']) for r in item['sources'])+'</p>'
    page += '<details><summary>First PDF · SHA-256</summary><code>'+item['sha256']+'</code></details></section>'
page += '</main><footer><a href="../">All papers</a><a href="../cite/">Citations</a></footer></body></html>\n'
target=root/'index.html'
if '--check' in sys.argv:
    assert target.read_text()==page
else:
    target.write_text(page)
