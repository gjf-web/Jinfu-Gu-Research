"""Move existing question and current answer before downloads and older editions.

Run before discoverability.py, which refreshes checksums. No HTML reserialization.
"""
from collections import Counter
from html import unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


class Inventory(HTMLParser):
    """Compare complete text nodes, tags (including links and IDs) and comments."""
    def __init__(self, html):
        super().__init__()
        self.items = Counter()
        self.feed(html)
        self.close()

    def handle_data(self, data):
        if data.strip():
            self.items['text', data.strip()] += 1

    def handle_comment(self, data):
        self.items['comment', data] += 1

    def handle_starttag(self, tag, attrs):
        self.items['tag', self.get_starttag_text()] += 1

    def handle_endtag(self, tag):
        self.items['end', tag] += 1


def move(html, paper):
    def find(pattern):
        hit = re.search(pattern, html, re.S)
        if not hit:
            raise ValueError((paper['slug'], pattern))
        return hit

    end = find(r'<p class="edition-note[^"]*">.*?</p>|<h1>[^<]+</h1><p lang="zh">[^<]+</p><p>Jinfu Gu</p>').end()
    question = re.search(r'<h2 class="question"[^>]*>(.*?)</h2>', html, re.S)
    if paper['slug'] == 'squashed-entanglement':
        # The joint edition keeps its question and both theorems in one section.
        parts = [find(r'<section class="reading"><h2 id="results">Main results</h2>.*?</section>')]
    elif question and ('<h2 id="results">Result and scope</h2>' in html or paper['slug'] == 'singular-controls'):
        # These editions kept the question in a historical disclosure. Only use
        # the current edition's answer, leaving older proof text in the disclosure.
        if unescape(question[1]) != paper['question']:
            raise ValueError('Question changed: ' + paper['slug'])
        parts = [question]
        if paper['slug'] == 'singular-controls':
            parts.append(find(r'<section class="reading" id="abstract">.*?</section>'))
        else:
            parts.append(find(r'<section(?: id="abstract")?><h2 id="results">Result and scope</h2>.*?</section>'))
        if 'id="scope-note"' in html:
            parts.append(find(r'<aside [^>]*id="scope-note"[^>]*>.*?</aside>'))
    elif question:
        parts = [find(r'<h2 class="question"[^>]*>.*?</h2>\s*<p[^>]*>.*?</p>')]
    else:
        parts = [find(r'<section class="reading" id="results">.*?</section>')]

    # Allow the separate citation generator to attach its aside to a heading.
    prefix = html[end:parts[0].start()]
    if not re.sub(r'<!-- cite identity -->.*?<!-- /cite identity -->', '', prefix, flags=re.S).strip():
        return html
    last = len(html)
    result = html
    for part in sorted(parts, key=lambda m: m.start(), reverse=True):
        if not end <= part.start() < part.end() <= last or part[0].count('<section') > 1:
            raise ValueError('Unsafe section boundary: ' + paper['slug'])
        result = result[:part.start()] + result[part.end():]
        last = part.start()
    result = result[:end] + '\n' + '\n'.join(m[0] for m in parts) + result[end:]
    if Inventory(html).items != Inventory(result).items:
        raise ValueError('Content changed: ' + paper['slug'])
    return result


def main():
    records = json.loads((ROOT / 'research.json').read_text())['records']
    changes = {}
    for paper in records:
        path = ROOT / paper['slug'] / 'index.html'
        before = path.read_text()
        after = move(before, paper)
        if move(after, paper) != after:
            raise ValueError('Unstable layout: ' + paper['slug'])
        if before != after:
            changes[path] = after
    if '--check' in sys.argv and changes:
        raise ValueError(list(changes))
    for path, text in changes.items():
        path.write_text(text)
    print(len(records), 'active papers checked,', len(changes), 'reordered')


if __name__ == '__main__':
    main()
