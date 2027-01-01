"""Build downloadable public edition records from the public archive only."""
from pathlib import Path as P
from html import escape
import hashlib, io, json, re, subprocess, sys, zipfile

base = 'https://gjf-web.github.io/Jinfu-Gu-Research/'
check = '--check' in sys.argv
def sha(data):
    return hashlib.sha256(data).hexdigest()

def save(path, data):
    path = P(path)
    if isinstance(data, str):
        data = data.encode()
    if path.exists() and path.read_bytes() == data:
        return
    if check:
        raise ValueError(str(path))
    path.parent.mkdir(exist_ok=True)
    path.write_bytes(data)

def dump(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2)+'\n').encode()

def archive(files):
    buf = io.BytesIO()
    # Use fixed ZIP metadata for reproducible archives. Dates are in history.json.
    with zipfile.ZipFile(buf, 'w') as z:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo(name)
            info.create_system = 3
            z.writestr(info, data)
    return buf.getvalue()

def mirror(k, url, data, local):
    f = P(k)/'index.html'
    s = f.read_text()
    tag = r'<meta [^>]*name="citation_pdf_url"[^>]*>'
    assert len(re.findall(tag,s)) == 1
    link = 'Selected PDF on arXiv'
    dest = url
    if local:
        save(P(k)/'paper.pdf', data)
        dest = base+k+'/paper.pdf'
        link = 'Full text PDF'
    meta = f'<meta name="citation_pdf_url" content="{escape(dest)}" data-edition-url="{escape(url)}">'
    s = re.sub(tag, lambda _:meta, s)
    s = re.sub(r'<!-- archive links -->.*?<!-- end archive links -->','',s,flags=re.S)
    marker = '<!-- display dates -->'
    assert s.count(marker)==1
    block = (f'<!-- archive links --><p><a href="{escape(dest)}">{link}</a> · '
             f'<a href="../evidence/{k}.zip" download>Download version evidence (ZIP)</a> · '
             '<a href="../evidence/">Verification guide</a></p><!-- end archive links -->')
    save(f,s.replace(marker,block+marker))
    sums = P(k)/'SHA256SUMS'
    if sums.exists():
        text = re.sub(r'(?m)^[a-f0-9]{64}(?=  '+re.escape(str(f))+r'$)',sha(f.read_bytes()),sums.read_text())
        save(sums,text)
    return dest

papers = json.loads(P('research.json').read_text())['records']
archived={'cluster-fidelity-gap', 'dephased-bell-squashing', 'hidden-spectrum-stability', 'cubic-octagon', 'partial-search', 'purification-order', 'qutrit-propagators', 'rank-five-collisions', 'repeater-multiplexing'}
papers += [json.loads(P(k,'record.json').read_text()) for k in sorted(archived)]
records = []
for p in sorted(papers,key=lambda r:r['slug']):
    k = p['slug']
    assert re.fullmatch('[a-z0-9-]+', k)
    hist = (P(k)/'display-history.json').read_bytes()
    h = json.loads(hist)
    assert h['slug']==k
    event = h['events'][0]
    commit = event['commit'].split('/')[-1]
    first, = [x for x in event['files'] if x['role']=='main']
    first_data = subprocess.check_output(['git','show',commit+':'+first['path']])
    assert sha(first_data)==first['sha256'] and first_data.startswith(b'%PDF')
    current = p['files'][0]
    url = current['contentUrl']
    local = url.startswith(base+'papers/')
    files = {'first-display.pdf':first_data, 'history.json':hist,
             'current-citation.bib':(P(k)/'citation.bib').read_bytes()}
    data = None
    if local:
        data = P(url.removeprefix(base)).read_bytes()
        assert sha(data)==current['sha256'] and data.startswith(b'%PDF')
        files['current.pdf'] = data
    else:
        assert url.startswith('https://arxiv.org/pdf/')
        files['current-arxiv.txt'] = (url+'\n').encode()
    dest = mirror(k,url,data,local)
    record = dict(slug=k, title=p['title'], authors=p['authors'], page=p['url'],
                  first_display=event['time'], first_commit=event['commit'], first_pages=event['pages'],
                  first_sha256=first['sha256'], current_edition_since=h['current_edition_since'],
                  selected_pdf=url, citation_pdf_url=dest, current_sha256_in_catalogue=current['sha256'],
                  current_included=local, history=p['display_history']['events_json'])
    files['manifest.json'] = dump(record)
    files['README.txt'] = (
        'The first PDF is the main file at the first public repository snapshot. It may differ in title, authors and scope from the current paper.\n'
        'Use the citation only for the selected current version. External arXiv selections are linked by version, not repackaged.\n'
        'History distinguishes commit times and successful deployments. Later matches certify identical bytes only at that later deployment.\n'
        'ZIP file timestamps are fixed for reproducibility. These records do not establish discovery dates, novelty or proof validity.\n'
        'To check the extracted files run shasum -a 256 -c SHA256SUMS in this folder.\n').encode()
    files['SHA256SUMS'] = ''.join(f'{sha(b)}  {n}\n' for n,b in sorted(files.items())).encode()
    blob = archive(files)
    save('evidence/'+k+'.zip',blob)
    records.append(dict(**record, bundle=base+'evidence/'+k+'.zip', bundle_sha256=sha(blob)))

save('evidence/manifest.json',dump(records))
save('evidence/bundles.sha256',''.join(f'{x["bundle_sha256"]}  {x["slug"]}.zip\n' for x in records))
rows = []
for x in sorted(records,key=lambda r:r['title'].casefold()):
    k = x['slug']
    rows.append(f'''<li id="{k}">{"Historical record · " if k in archived else ""}<a href="../{k}/">{escape(x['title'])}</a>
<br><small>First display {x['first_display'][:10]} · Selected edition since {x['current_edition_since'][:10]}</small>
<br><a href="{k}.zip" download>Evidence ZIP</a> · <a href="../timeline/#{k}">Timeline</a> · <a href="{x['selected_pdf']}">Selected PDF</a></li>''')
save('evidence/index.html',f'''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Public preprint versions and evidence | Jinfu Gu</title>
<link rel="canonical" href="{base}evidence/">
<style>body{{max-width:52rem;margin:auto;padding:2rem 5%;font:1rem/1.6 system-ui;color:#122940;overflow-wrap:anywhere}}a{{color:#154f95}}li{{border-top:1px solid #ccd8e2;padding:1em 0}}li:target{{background:#edf6ff}}li>a:first-child{{font:1.3rem Georgia}}input{{font:inherit;width:95%;padding:.5em}}</style>
<nav><a href="../">Archive</a> · <a href="../timeline/">Timeline</a> · <a href="../cite/">How to cite</a> · <a href="https://github.com/gjf-web/Jinfu-Gu-Research/releases">GitHub releases</a></nav>
<h1>Public version evidence</h1>
<p>Each ZIP includes the first public display PDF, current citation, version history, deployment references and SHA-256 checksums. The selected PDF is included for local editions. Joint arXiv editions use versioned links to preserve the authors’ chosen source.</p>
<p lang="zh-Hans">日期按展示仓库提交记录列出。部署记录单独核对，后续同一文件的部署不能证明此前已上线。首版与现版的作者、结论和范围可能不同。</p>
<details><summary>How to verify a version</summary><p>Extract one ZIP and run <code>shasum -a 256 -c SHA256SUMS</code> inside it. Compare the first PDF digest to the file at the linked commit. Check the Pages status for that commit or the labelled later match. ZIP timestamps are fixed. Release dates refer to the archive only and do not establish scientific priority.</p></details>
<p><a href="../public-versions.json">Paper identities and page hashes</a> · <a href="release-diff.json">Changes since the first release</a> · <a href="https://github.com/gjf-web/Jinfu-Gu-Research/releases/tag/evidence-2026-12-28">First archive release</a></p>
<p><a href="manifest.json">Manifest</a> · <a href="bundles.sha256">ZIP checksums</a></p>
<input type="search" aria-label="Filter papers" placeholder="Filter by title, slug or date"><p><output>{len(rows)} papers</output></p>
<ol>{''.join(rows)}</ol><script>
document.querySelector('input').oninput=function(){{let n=0;for(const li of document.querySelectorAll('li')){{li.hidden=!this.value.toLowerCase().trim().split(/\\s+/).every(t=>(li.id+' '+li.textContent).toLowerCase().includes(t));if(!li.hidden)n++}}document.querySelector('output').textContent=n+(n===1?' paper':' papers')}}
</script></html>
''')
print(len(records),'packages,',sum(x['current_included'] for x in records),'local mirrors')
