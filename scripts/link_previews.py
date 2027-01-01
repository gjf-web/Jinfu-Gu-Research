"""Run from project root before discoverability.py. --check needs only Python.
Rendering new titles uses Pillow and the macOS system fonts. Checked-in images
keep builds independent of the rendering environment.
"""
import hashlib, json, re, sys
from html import escape, unescape
from pathlib import Path

BASE = 'https://gjf-web.github.io/Jinfu-Gu-Research/'
HUBS = {
    '': 'Quantum information, computing and mathematical physics',
    'featured': 'Selected research preprints',
    'citations': 'External citations and independent checks',
    'cite': 'Citing the preprints',
    'origins': 'Find papers by the original problem',
    'zh': '量子开放问题与研究论文',
    'questions': 'Research questions and results',
    'topics': 'Quantum open problems by topic',
}
MARK = re.compile(r'<!-- link preview -->.*?<!-- /link preview -->', re.S)


def card_path(slug, title, field):
    key = hashlib.sha256((title+'\n'+field).encode()).hexdigest()[:12]
    return Path('previews') / f'{slug or "home"}-{key}.png'


def render(path, title, field):
    from PIL import Image, ImageDraw, ImageFont
    fonts = Path('/System/Library/Fonts/Supplemental')
    img = Image.new('RGB', (1200, 630), '#102c46')
    draw = ImageDraw.Draw(img)
    def label(x, y, text, size, color):
        face = ImageFont.truetype(str(fonts/'Arial Bold.ttf'), size)
        assert draw.textlength(text, font=face) < 1065, text
        draw.text((x,y), text, font=face, fill=color, anchor='lm')
    draw.rectangle((0,0,17,629), fill='#75d8c3')
    label(76,82,'Jinfu Gu',36,'white')
    label(76,552,field.upper(),25,'#75d8c3')
    draw.line((76,494,1122,494), fill='#608095', width=2)
    zh = not title.isascii() and any(ord(c)>0x3000 for c in title)
    font = '/System/Library/Fonts/STHeiti Medium.ttc' if zh else str(fonts/'Georgia.ttf')
    for size in range(78,30,-2):
        face = ImageFont.truetype(font,size)
        lines = ['']
        for word in (list(title) if zh else title.split()):
            test = (lines[-1]+('' if zh else ' ')+word).strip()
            if draw.textlength(test,font=face) > 1040:
                lines.append(word)
            else:
                lines[-1]=test
        pitch = round(size*1.28)
        if pitch*len(lines)<=335 and all(draw.textlength(t,font=face)<=1040 for t in lines):
            break
    else:
        raise ValueError(title)
    for i,line in enumerate(lines):
        draw.text((74,305+pitch*(i-(len(lines)-1)/2)),line,font=face,anchor='lm',fill='#fffaf0')
    path.parent.mkdir(exist_ok=True)
    img.save(path)


def enrich(html, slug, paper=None):
    html = MARK.sub('',html)
    title = paper['title'] if paper else HUBS[slug]
    field = paper['field']+'  /  Preprint' if paper else 'Research archive'
    image = BASE+card_path(slug,title,field).as_posix()
    url = BASE+(slug+'/' if slug else '')
    head = html.split('</head>')[0]
    desc = unescape(re.search(r'<meta name="description" content="([^"]*)"',head)[1])
    tags = []
    if paper and 'ld+json' not in head:
        pdf = re.search(r'name="citation_pdf_url" content="([^"]+)"',head)[1]
        data = {'@context':'https://schema.org','@type':'ScholarlyArticle',
                'headline':title,'url':url,'image':image,'description':desc,
                'author':[{'@type':'Person','name':a} for a in paper['authors']],
                'encoding':{'@type':'MediaObject','contentUrl':pdf,'encodingFormat':'application/pdf'}}
        tags.append('<script type="application/ld+json">'+json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')+'</script>')
    html = html.replace('name="twitter:card" content="summary"', 'name="twitter:card" content="summary_large_image"')
    for key,value in {'og:type':'article' if paper else 'website','og:url':url,
                      'og:title':title if paper else title+' | Jinfu Gu','og:description':desc,
                      'og:image':image,'og:image:width':'1200','og:image:height':'630',
                      'og:image:alt':title+' | Jinfu Gu','twitter:card':'summary_large_image',
                      'twitter:image':image,'twitter:image:alt':title+' | Jinfu Gu'}.items():
        attr = 'name' if key.startswith('twitter') else 'property'
        if f'{attr}="{key}"' not in head:
            tags.append(f'<meta {attr}="{key}" content="{escape(value)}">')
    block = '<!-- link preview -->'+'\n'.join(tags)+'<!-- /link preview -->'
    return html.replace('</head>',block+'</head>',1)


def main():
    check = '--check' in sys.argv
    locked = json.loads(Path('citations.json').read_text())['protected_live_slugs']
    pages = dict.fromkeys(HUBS)
    for r in json.loads(Path('research.json').read_text())['records']:
        if r['slug'] not in locked:
            pages[r['slug']] = r
    for slug,paper in pages.items():
        title = paper['title'] if paper else HUBS[slug]
        field = paper['field']+'  /  Preprint' if paper else 'Research archive'
        img = card_path(slug,title,field)
        if not img.exists() and not check:
            render(img,title,field)
        assert img.read_bytes()[16:24] == bytes.fromhex('000004b000000276'), img
        path = Path(slug)/'index.html'
        old = path.read_text()
        new = enrich(old,slug,paper)
        assert new == enrich(new,slug,paper) and new.count('property="og:image"')==1, path
        if old != new:
            if check:
                raise ValueError(path)
            path.write_text(new)
        sums = path.parent/'SHA256SUMS'
        if slug and sums.is_file() and not check:
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            text = re.sub(r'(?m)^[0-9a-f]{64}(?=  index\.html$)',digest,sums.read_text())
            if text != sums.read_text():
                sums.write_text(text)
    print(len(pages),'link previews verified')


if __name__ == '__main__':
    main()
