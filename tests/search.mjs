// Run from repository root with Node 20+. No network or third-party packages.
import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';
import { openPage } from './archive-page.mjs';

const read = file => readFileSync(file, 'utf8');
const records = file => JSON.parse(read(file)).records;
const catalog = records('research.json');
const problems = records('questions/problems.json');
const slugs = catalog.map(r => r.slug);
const queries = read('tests/queries.tsv').trim().split('\n').map(line => line.split('\t'));
assert.deepEqual(queries.map(row=>row[0]).sort(), [...slugs].sort());
const cases = [];
function test(group,q,expected,mode='first') {
  assert.ok(q && expected != null);
  cases.push({group,q,expected,mode});
}
const exact = (q, ...ids) => test('ID sets',q,ids,'set');
const reject = q => test('Negative IDs',q,[],'set');
for (const r of catalog) {
  const p = problems.find(p => p.url === r.url);
  test('Questions',p.question,r.slug);
  test('Catalog',r.question,r.slug);
  test('Titles',r.title,r.slug);
  test('ZH topics',p.subject_zh,r.slug);
  // Short file labels are indexed as body text, so this measures lookup, not generalization.
  test('Paper URL',r.url,r.slug);
  test('PDF URL',r.url.split(r.slug+'/')[0]+'papers/'+r.slug+'.pdf',r.slug);
  test('Slug words',r.slug.replaceAll('-',' '),r.slug);
}
for (const [slug,en,zh] of queries) {
  test('EN paraphrases',en,slug);
  test('ZH paraphrases',zh,slug);
}

// Extra short queries with close competitors. These are regression cases too.
for (const line of read('tests/short-queries.tsv').trim().split('\n')) {
  const [slug,en,zh] = line.split('\t');
  assert.ok(slugs.includes(slug));
  test('Short EN',en,slug);
  test('Short ZH',zh,slug);
}

// A mechanical stress test. Take the first five nontrivial words of each
// abstract in its original order. These fragments can be ambiguous.
const common = new Set('this that which when into with from then have will under over using show prove study consider paper give obtain their these there'.split(' '));
for (const r of catalog) {
  const words = r.abstract.toLowerCase().match(/[a-z]{4,}/g).filter(w=>!common.has(w));
  test('Fragments',words.slice(0,5).join(' '),r.slug);
}

// Expected labels come from the catalog and explicit examples, never the search index.
const sources = new Map();
function expectSource(id,slug) {
  if (!sources.has(id)) sources.set(id,new Set());
  sources.get(id).add(slug);
}
for (const r of catalog) {
  for (const src of r.sources) {
    if (!src.identifier) continue;
    const id = src.identifier.replace(/^OQP |^QIQCOP |^arXiv:|^DOI /,'').replace(/ \(withdrawn\)$/,'');
    if (id==='fixed-density-injections') continue;
    expectSource(id.replace(/v\d+$/,''),r.slug);
  }
  for (const term of r.search_terms) if (term.startsWith('QSP-')) expectSource(term,r.slug);
}
for (const [id,ids] of sources) exact(id,...ids);
for (const r of catalog) for (const s of r.sources) {
  if (/^arXiv:/.test(s.identifier) && s.url.includes('#')) {
    exact(s.url,...sources.get(s.identifier.slice(6).replace(/v\d+$/,'')));
  }
}
for (const r of records('arxiv.json').filter(r=>r.slug)) {
  for (const id of [r.id.slice(0,-2), 'arXiv:'+r.id, r.pdf, r.doi]) exact(id,r.slug);
}
const collection = catalog.filter(r=>r.topic.startsWith('Q50 #'));
exact('Q50',...collection.map(r=>r.slug));
for (const r of collection) {
  const [label] = r.topic.split(' ·');
  exact(label,r.slug);
  exact(label.slice(4),r.slug);
  exact(label.replace(' #','-')+' quantum',r.slug);
}
for (const [id,slug] of Object.entries({
  Q08:'weak-coin-flipping',q8:'weak-coin-flipping','A55 Q08 2612.13231':'weak-coin-flipping',
  'ＯＱＰ　Ａ５５':'weak-coin-flipping','E07':'three-qubit-entanglement',
  'F20的论文':'scrooge-heredity','P01':'scrooge-stability','P04':'hidden-spectrum-stability',
  P05:'continuous-monitoring',P06:'measurement-visible-transport','QT-P07':'reflection-symmetry',
  'qt–p8':'pxp-backflow',P10:'passive-certification',P16:'query-transport',
  'A45 2107.00677':'cubic-octagon','Q50 #49 arXiv:2611.06369v1':'stationary-xxz-asep',
  'quantum 50 #31':'cubic-grid-minors','arXiv:2411.04300v3':'ising-gibbs-sampling',
  'https://openquantumproblems.com/p/N7':'exact-bell-self-testing',
  'https://arxiv.org/abs/quant-ph/9604034':'fragment-information'
})) exact(id,slug);
exact('B-20','monitored-haar-circuits','monitored-qubits');
exact('Q50 2611.06369','stationary-xxz-asep');
exact('Q50#49','stationary-xxz-asep');
exact('Q50 49','stationary-xxz-asep');
exact('q-08','weak-coin-flipping');
exact('QT P07','reflection-symmetry');
exact('https://doi.org/10.48550/arXiv.2612.13231','weak-coin-flipping');
exact('arXiv:2608.20063v1','ppt-catalysis','squashed-entanglement');
exact('2609.23189','gaussian-tomography','gaussian-block-threshold');
for (const [q,id] of Object.entries({
  '2608.20063':'ppt-catalysis', 'B20':'monitored-haar-circuits','B20 qubit':'monitored-qubits','B20 量子比特':'monitored-qubits',
  'Q50 graph state':'cubic-grid-minors','2608.20063 catalysis':'ppt-catalysis',
  '2608.20063 CEMI':'squashed-entanglement','2609.23189 single-copy':'gaussian-tomography',
  '2609.23189 collective measurement size':'gaussian-block-threshold',
  '2509.12014 thermal purification':'long-range-gibbs','quant-ph/0309021 heredity':'scrooge-heredity'
})) test('ID ranking',q,id);
for (const q of [
  'Q-999 quantum','Q 999 quantum','B-200 quantum','Q50 9999.99999','Q999 quantum','9999.99999 quantum','Q999','9999.99999','q9999 entropy','Z999 entanglement',
  'B200 quantum','B2 quantum','B20 Q999','B20 A55','A55 2612.22293','Q50 #999',
  'Q50-999 quantum','#999 quantum','Q50 #49 #31','Q50 #31 2611.06369','Q999中文量子问题',
  'E18 quantum','S4 quantum','SS1 quantum','QT-P99 quantum','不存在的Ａ９９９量子论文',
  'QSP-000000000000000000000000 quantum','op_0000000000000000 quantum','QSP-edce5860ebc4744d26b55d0e quantum',
  'arXiv:9999.99999v3 quantum','https://arxiv.org/pdf/9999.99999v2.pdf quantum',
  'arXiv:quant-ph/9999999 quantum','10.1103/PhysRevA.99.999999 quantum','2612.132319 quantum',
  '2612.1323 quantum','arXiv:2612.13231x quantum','Q08 9999.99999 weak coin flipping',
  'B20 9999.9999','2608.20063 2612.22372','quantum 50 #999','2612.13091 quantum'
]) reject(q);
for (const q of ['zzzxxyy','深海火山沉积物','quantum ornithorhynchus','火星地质勘探量子','galactic palaeontology']) {
  test('Off topic',q,[],'set');
}
const ref = process.argv.find(a=>a.startsWith('--ref='))?.slice(6);
const verbose = process.argv.includes('--verbose');
for (const path of ['questions/index.html','index.html']) {
  const page = openPage(path,ref);
  assert.deepEqual(page.visible(),slugs);
  if (path.startsWith('questions/')) {
    const json = JSON.parse(page.html.match(/<script type="application\/ld\+json">([^<]+)<\/script>/)[1]);
    assert.equal(json.numberOfItems,slugs.length);
    assert.deepEqual(json.itemListElement.map(x=>x.url), catalog.map(r=>r.url));
  }
  const stats = {};
  for (const {group,q,expected,mode} of cases) {
    const got = page.search(q);
    const ok = mode==='set'
      ? expected.length===got.length && expected.every(id=>got.includes(id))
      : got[0]===expected;
    const row = stats[group] ??= {pass:0,total:0};
    row.total++;
    row.pass += Number(ok);
    if (mode==='first') row.top3 = (row.top3 || 0) + Number(got.slice(0,3).includes(expected));
    if (verbose && !ok) console.log(group,q,expected,'got',got.length,got.slice(0,3));
  }
  console.log(path,ref ?? 'workspace',cases.length,'cases');
  console.table(stats);
  if (ref || process.argv.includes('--report')) continue;

  for (const [group,row] of Object.entries(stats)) {
    // A short label can have equally plausible neighbors. Report Top 1
    // even when the regression requirement is recall in the first three.
    const accepted = group==='Slug words' ? row.top3 : row.pass;
    if (accepted !== row.total) {
      console.error(group,'failed',row.total-accepted);
      process.exitCode=1;
    }
  }
  for (const q of [problems[0].question,queries.find(a=>a[0]==='ising-gibbs-sampling')[2]]) {
    assert.equal(page.search(q).length,1);
  }
  assert.deepEqual(page.search(''),slugs);
  const fieldOf = id => page.rows.find(r=>r.id===id).querySelector('.field').textContent;
  const label = fieldOf('monitored-qubits');
  page.search('B20');
  assert.match(fieldOf('monitored-haar-circuits'),/Original question/);
  assert.match(fieldOf('monitored-qubits'),/Special case/);
  page.search('Q999 quantum');
  assert.deepEqual(page.search(''),slugs);
  assert.equal(fieldOf('monitored-qubits'),label);
  // An impossible ID must defeat even an exact title or verbatim question.
  for (const [i,r] of catalog.entries()) {
    assert.deepEqual(page.search('Q'+(900+i)+' '+r.title),[]);
    assert.deepEqual(page.search(r.question+' 9999.'+(90000+i)),[]);
  }
  assert.deepEqual(page.search(''),slugs);
  for (const field of new Set(catalog.map(r=>r.field))) {
    page.area.value=field;
    page.area.fire('change');
    assert.deepEqual(page.visible(),catalog.filter(r=>r.field===field).map(r=>r.slug));
  }
  assert.deepEqual(page.search('Q08','Quantum many-body physics'),[]);
  assert.deepEqual(page.search('Q08','Quantum computing'),['weak-coin-flipping']);
  page.form.fire('submit');
  assert.deepEqual(page.visible(),['weak-coin-flipping']);
  assert.deepEqual(page.search('   '),slugs);
  assert.deepEqual(openPage(path,ref,'Q50 #49').visible(),['stationary-xxz-asep']);
}
