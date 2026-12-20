// Small DOM adapter for the static archive. Execute the page's actual search
// scripts unchanged in Node, including the input/submit/area event handlers.
import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { createContext, runInContext } from 'node:vm';
import assert from 'node:assert/strict';

const entities = {amp:'&', lt:'<', gt:'>', quot:'"', apos:"'", nbsp:'\u00a0'};
const decode = s => s.replace(/&(\w+);/g, (m,k) => entities[k] ?? m);
const text = s => decode(s.replace(/<[^>]*>/g, ''));
const attr = (s,key) => decode(s.match(new RegExp(' '+key+'="([^"]*)"'))?.[1] ?? '');
function target(props = {}) {
  const events = {};
  return Object.assign(props, {
    addEventListener(name, callback) { events[name] = callback; },
    fire(name) { events[name]({preventDefault(){}}); }
  });
}

export function openPage(path, ref, query = '') {
  const read = file => ref
    ? execFileSync('git', ['show', ref+':'+file], {encoding:'utf8', maxBuffer:4000000})
    : readFileSync(file, 'utf8');
  const html = read(path);
  const rows = Array.from(html.matchAll(/<section class="row"([^>]*)>([\s\S]*?)<\/section>/g),
    ([,attrs,body]) => {
      assert.doesNotMatch(attrs.replace(/"[^"]*"/g,""), /\shidden\b/);
      assert.match(body, /<a [^>]*href=/);
      assert.match(body, /href="[^"]*(?:\.pdf|arxiv\.org\/pdf\/)[^"]*"/);
      assert.match(body, /href="[^"]*#cite"/);
      const elements = {
        '.field': body.match(/<div class="field"[^>]*>([\s\S]*?)<\/div>/)?.[1],
        h2: body.match(/<h2[^>]*>([\s\S]*?)<\/h2>/)?.[1],
        '.subject': body.match(/<p class="subject"[^>]*>([\s\S]*?)<\/p>/)?.[1],
        '.topic': body.match(/<p class="topic"[^>]*>([\s\S]*?)<\/p>/)?.[1]
      };
      const nodes = {};
      return {
        id:attr(attrs,'id'), dataset:{field:attr(attrs,'data-field'), search:attr(attrs,'data-search')},
        textContent:text(body), hidden:false,
        querySelector(key) {
          assert.ok(elements[key], 'No '+key+' in '+this.id);
          return nodes[key] ??= {textContent:text(elements[key])};
        }
      };
    });
  const input = target({value:''}), area = target({value:''});
  const form = target({elements:[input,area]});
  const count = {}, empty = {dataset:{}, before(row) {
    rows.splice(rows.indexOf(row),1);
    rows.push(row);
  }};
  const elements = {'form[role=search]':form, '#count':count, '#empty':empty};
  const document = {
    querySelector(selector) { return elements[selector]; },
    querySelectorAll(selector) { assert.equal(selector,'.row'); return rows.slice(); }
  };
  const location = new URL('https://example.org/'+path+'?q='+encodeURIComponent(query));
  const history = {replaceState(state,title,url) { location.href = url.href; }};
  const context = createContext({document, location, history, window:target(), URL, URLSearchParams});
  for (const [,attrs,code] of html.matchAll(/<script([^>]*)>([\s\S]*?)<\/script>/g)) {
    if (attr(attrs,'type') === 'application/ld+json') continue;
    const src = attr(attrs,'src');
    runInContext(src ? read(join(dirname(path),src)) : code, context, {filename:src || path});
  }
  function visible() {
    const ids = rows.filter(r => !r.hidden).map(r => r.id);
    assert.equal(count.textContent, '('+ids.length+')');
    assert.equal(empty.hidden, ids.length>0);
    return ids;
  }
  function search(q, field = '') {
    area.value = field;
    input.value = q;
    input.fire('input');
    assert.equal(location.searchParams.get('q'), q.trim() || null);
    return visible();
  }
  return {rows, search, visible, input, form, area, location, html};
}
