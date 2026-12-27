// Shared by the paper archive and the question index. No network requests.
(() => {
  'use strict';
  const fold = s => s.normalize('NFKD').replace(/[\u0300-\u036f]/g,'')
    .toLowerCase().replace(/[‐‑‒–—−]/g,'-').replace(/\s+/g,' ').trim();

  // Recognize identifiers *before* tokenization, even if they have no postings.
  // A version designates the same work. Never prefix-match an arXiv number.
  function canonicalId(id) {
    return fold(id).replace(/^10\.48550\/arxiv\./,'').replace(/^qt[- ]?(?=p\d)/,'')
      .replace(/^([a-z]{1,3}|#)0+(?=\d)/,'$1')
      .replace(/^((?:hexagon )?\d{4}\.\d{4,5}|(?:quant-ph|math-ph|math)\/\d{7})v\d+$/,'$1');
  }
  function parse(raw) {
    let text = fold(raw.replace(/\bGAP\b/g,'GAP ensemble'))
      .replace(/\b(arxiv\.org\/(?:abs|pdf|html)\/[^\s?#]+)[?#]\S*/g,'$1')
      .replace(/(?:https?:\/\/)?(?:www\.)?(?:arxiv\.org\/(?:abs|html|pdf)|doi\.org|openquantumproblems\.com\/np?|qiqc-op\.com\/problem)\//g,' ')
      .replace(/\.pdf\b/g,' ').replace(/(?<![.a-z0-9])(?:arxiv|doi|oqp|qiqcop)\b\s*:?\s*/g,' ')
      .replace(/\b(q|b|e|f|n|pa|pm|po)\s+(\d+)\b(?!\.\d)/g,'$1$2')
      .replace(/\b(a|q|b|e|f|n|p|pa|pm|po)-(\d+)\b/g,'$1$2')
      .replace(/\bquantum\s+50\b/g,'q50')
      .replace(/\bq50\s*(?:[-:#/]\s*|\s+)(\d+)\b(?!\.\d)/g,'q50 #$1')
      .replace(/\bqt[ -]?p(\d+)\b/g,'p$1');
    const ids = new Set();
    const pattern = /(?<![a-z0-9])(?:hexagon \d{4}\.\d{4,5}(?:v\d+)?|10\.\d{4,9}\/[a-z0-9./()_+-]+|(?:quant-ph|math-ph|math)\/[a-z0-9]+|[0-9]{4}\.[0-9]{4,}[a-z0-9]*|chalmers \d+|qsp-[a-z0-9]+|op_[a-z0-9]+|#\s*\d+|[a-z]{1,3}\d+)(?![a-z0-9])/g;
    text = text.replace(pattern,id => {
      // Common physical notation (e.g. Laughlin V₁) is not a problem code.
      if (/^(?:v|u|su|so|sp|z)[123]$/.test(id)) return id;
      ids.add(canonicalId(id.replace(/\.$/,'').replace(/^#\s+/,'#')));
      return ' ';
    });
    return {ids:[...ids], text:text.trim()};
  }

  // Normalize equivalent expressions on both sides. Use concept words, never
  // paper-specific boosts: a new paper inherits the same vocabulary.
  const phrases = [
    [/\b(?:uniqueness|uniquely|unique)\b/g,'unique'],
    [/\b(?:inheritance|hereditary)\b/g,'heredity'],
    [/\b(?:interrogation|evolution)\s+(?:times?|duration)\b/g,'evolution time'],
    [/\b(?:lower cutoff|minimum allowed|shortest allowed)\b/g,'minimum'],
    [/\b(?:ordered|sequential|systematic|fixed order)\b/g,'ordered'],
    [/\b(?:mix|mixes|mixing)\b/g,'mixing'],
    [/\b(?:purified|purify|purification)\b/g,'purification'],
    [/\b(?:independent of energy|energy independent|energy unbounded|without an energy bound)\b/g,'unbounded energy'],
    [/\bkardar parisi zhang\b/g,'kpz'],
    [/\bgreenberger horne zeilinger\b/g,'ghz'],
    [/\b(?:tfim|transverse field ising model)\b/g,'transverse field ising'],
    [/\b(?:mbqc|measurement based quantum comput(?:ing|ation))\b/g,'measurement based computation'],
    [/\bprojected entangled pair states?\b/g,'peps'],
    [/\bgaussian adjusted projected\b/g,'gap ensemble'],
    [/\b(?:three level|3 level|qutrits?)\b/g,'qutrit'],
    [/\b(?:3 regular|three regular|degree three)\b/g,'cubic'],
    [/\b(?:2d|two dimensional)\b/g,'2d'],
    [/\b(?:3d|three dimensional)\b/g,'3d'],
    [/\b(?:1d|one dimensional)\b/g,'1d'],
    [/\b(?:many party|multi party)\b/g,'multipartite'],
    [/\b(?:two cop(?:y|ies)|pair of copies|2 copies)\b/g,'twocopy'],
    [/\b(?:single (?:specimen|copy)|individual copies)\b/g,'singlecopy'],
    [/\b(?:all to all|fully connected)\b/g,'fullyconnected'],
    [/\b(?:volume scaling|volume law|extensive entanglement)\b/g,'volumelaw'],
    [/\b(?:area scaling|area law)\b/g,'arealaw'],
    [/\b(?:non commuting|non commutative)\b/g,'noncommuting'],
    [/\bmax cut\b/g,'maxcut'],
    [/\b(?:coin toss(?:ing)?|coin flip(?:ping)?|toss a (?:weak )?(?:quantum )?coin)\b/g,'coin'],
    [/\b(?:eight cycle|octagon)\b/g,'octagon'],
    [/\b(?:self tests?|self testing)\b/g,'selftest'],
    [/\b(?:normalized|normalised|normalization|normalisation)\b/g,'normalized'],
    [/\b(?:trotterization|trotterisation)\b/g,'trotter'],
    [/\b(?:auxiliary|ancillas?|ancillary)\b/g,'ancilla'],
    [/\b(?:deterministic|determinism)\b/g,'determinism'],
    [/\b(?:stabiliser|stabilizer)s?\b/g,'stabilizer'],
    [/\b(?:centre|center)\b/g,'center'],
    [/\b(?:optimisation|optimising|optimizing)\b/g,'optimization'],
    [/\b(?:estimating|estimate|estimation)\b/g,'estimation'],
    [/\b(?:measuring|measurements?|measure)\b/g,'measurement'],
    [/\b(?:learn|learning|learned|learnt)\b/g,'learning']
  ];
  const zh = {
    唯一性:'unique', 唯一:'unique', 遗传性:'heredity', 稳定性:'stability', 协变:'covariant',
    顺序:'ordered', 顺次:'ordered', 有序:'ordered', 依次:'ordered', 投币:'coin',
    高效:'efficient', 相互作用:'interaction', 热力学:'thermal', 不对易:'noncommuting',
    哈密顿量:'hamiltonian', 哈密顿:'hamiltonian', 伊辛:'ising', 横场:'transverse field',
    一维:'1d', 二维:'2d', 三维:'3d', 吉布斯:'gibbs', 混合时间:'mixing time',
    快速混合:'rapid mixing', 扫描:'scan', 采样:'sampling', 热浴:'bath', 热态:'thermal state',
    热化:'thermalization', 热操作:'thermal operations', 温度:'temperature', 热平衡:'equilibrium',
    自旋:'spin', 算符:'operator', 算子:'operator', 传播:'spreading', 测量:'measurement',
    监测:'monitored', 连续:'continuous', 轨迹:'trajectory', 谐波:'harmonic', 动力学:'dynamics',
    玻恩:'born', 波恩:'born', 概率:'probability', 条件:'conditional', 纯态:'pure state',
    局部:'local', 局域:'local', 局域维数:'local dimension', 多体:'multipartite', 双体:'bipartite',
    量子比特:'qubit', 比特:'qubit', 三能级:'qutrit', 四能级:'four level', 纠缠:'entanglement',
    量子:'quantum', 环境:'environment', 片段:'fragment', 系综:'ensemble', 设计:'design',
    二阶:'second', 典型:'typical', 平均:'average', 浅层:'shallow', 随机:'random', 电路:'circuit',
    体积律:'volumelaw', 面积律:'arealaw', 能隙:'gap', 谱隙:'gap', 有隙:'gapped', 基态:'ground state',
    长程:'long range', 幂律:'power law', 临界:'critical', 绝热:'adiabatic', 边界:'boundary',
    近似:'approximation', 对数:'logarithmic', 修正:'correction', 能量:'energy', 能壳:'energy shell',
    过滤:'filtering', 滤波:'filtering', 信号:'signal', 退相位:'dephasing', 衰减:'decay',
    互信息:'mutual information', 信息回流:'information backflow', 可访问信息:'accessible information',
    隐藏谱:'hidden spectrum', 秩五:'rank five', 低秩:'low rank', 层析:'tomography',
    重构:'reconstruction', 重建:'reconstruction', 高斯:'gaussian', 无界:'unbounded',
    联合测量:'collective measurement', 单副本:'singlecopy', 双副本:'twocopy', 两份:'twocopy',
    逐个测量:'singlecopy measurement', 逐份测量:'singlecopy measurement', 单份:'singlecopy', 相干:'coherent', 副本:'copy', 纯化:'purification', 中继:'repeater',
    交换:'swapping', 贝尔:'bell', 自检验:'selftest', 自测试:'selftest', 辅助:'auxiliary',
    预告:'heralded', 预示:'heralded', 光子:'photon', 丢失:'loss', 损耗:'loss', 保真度:'fidelity',
    线性光学:'linear optics', 分解:'decomposition', 标签:'label', 制备:'preparation',
    催化:'catalysis', 关联:'correlated', 压缩纠缠:'squashed entanglement', 可逆:'reversible',
    掷硬币:'coin', 抛硬币:'coin', 硬币:'coin', 偏差:'bias', 轮数:'rounds', 通信:'communication',
    查询:'query', 标记:'marked', 搜索:'search', 成员:'membership', 优化:'optimization',
    最大割:'maxcut', 八边形:'octagon', 三正则:'cubic', 格罗弗:'grover', 劳夫林:'laughlin',
    克尔:'kerr', 海森堡:'heisenberg', 脉冲:'pulse', 全局:'global', 集体:'collective',
    克劳斯:'kraus', 泡利:'pauli', 里德堡:'rydberg', 安德森:'anderson', 磁振子:'magnon',
    时间:'time', 全连接:'fullyconnected', 演化:'evolution', 学习:'learning', 误差:'error',
    单控制:'single control', 陷阱:'trap', 缺陷:'defect', 开放系统:'open system',
    稳定子:'stabilizer', 确定性:'determinism', 纠错码:'error correcting code', 存储:'memory'
  };
  const hanWords = new RegExp(Object.keys(zh).sort((a,b)=>b.length-a.length).join('|'),'g');
  const stop = new Set(('a an the and or is be being been are was were if of for by from to on in at it its '+
    'how do does can could would should did when why where which what who will has have had as under with '+
    'there any every much many all this that these their then than into such only over between i we using '+
    'one two about also some more most so given remain still arbitrarily').split(' '));
  const literal = s => fold(s).replace(/[^\p{L}\p{N}]+/gu,' ').trim();
  function terms(s) {
    let line = literal(s);
    const out = new Set();
    for (const block of line.match(/\p{Script=Han}+/gu) || []) {
      // Keep untranslated terminology searchable but don't reward overlaps
      // through particles like 的 or fragments of larger technical phrases.
      const rest = block.replace(hanWords, word => {
        out.add(word);
        line += ' '+zh[word];
        return ' ';
      });
      for (const span of rest.split(/[ 的了吗]/)) {
        for (let i=1;i<span.length;i++) out.add(span.slice(i-1,i+1));
      }
    }
    for (const [pattern,to] of phrases) line = line.replace(pattern,to);
    for (let t of line.match(/[a-z0-9]+|[α-ω]+/gu) || []) {
      if (stop.has(t)) continue;
      if (t.length>4 && !/(ss|is|us|ps|gs)$/.test(t)) t=t.replace(/ies$/,'y').replace(/s$/,'');
      out.add(t);
    }
    return out;
  }

  const form = document.querySelector('form[role=search]');
  const [input,area] = form.elements;
  const end = document.querySelector('#empty');
  const count = document.querySelector('#count');
  const df = new Map();
  const docs = Array.from(document.querySelectorAll('.row'), (row,ordinal) => {
    const {ids,focus,body,titles} = archiveSearchIndex[row.id] ??
      {ids:{}, focus:[row.querySelector('h2').textContent], body:row.textContent, titles:{}};
    const field = row.querySelector('.field');
    const roles = new Map();
    for (const [key,role] of Object.entries(ids)) {
      const id = canonicalId(key);
      if (roles.has(id)) continue;
      const titleWords = terms(titles[key] || '');
      roles.set(id,{key,role,titleWords});
    }
    const primary = terms(focus.join(' '));
    const words = terms(body+' '+row.id);
    for (const t of primary) words.add(t);
    for (const t of words) df.set(t,(df.get(t)||0)+1);
    const tokens = literal(body).split(' ').filter(t=>!stop.has(t));
    return {row, ordinal, roles, primary, words, tokens, field, fieldText:field.textContent, labels:focus.map(literal)};
  });

  // Reward phrases copied from an abstract with some intervening words
  // omitted. Use exact tokens, in order, within a short span.
  function phraseWeight(tokens,needle) {
    if (needle.length<3 || needle.length>tokens.length) return 1;
    let factor=1;
    for (let i=0;i<tokens.length;i++) {
      if (tokens[i]!==needle[0]) continue;
      let k=1;
      for (let j=i+1;j<tokens.length && j<i+3*needle.length;j++) {
        if (tokens[j]!==needle[k]) continue;
        k++;
        if (k===needle.length) {
          if (j-i+1===needle.length) return 3;
          factor=2;
          break;
        }
      }
    }
    return factor;
  }

  function rank(raw) {
    // A pasted archive permalink or PDF identifies one record, even with a fragment.
    const link = fold(raw).match(/^(?:https?:\/\/gjf-web\.github\.io\/jinfu-gu-research\/)?(?:papers\/([a-z0-9-]+)\.pdf|([a-z0-9-]+)\/(?:index\.html|record\.json)?)(?:[?#].*)?$/);
    const {ids,text} = parse(link ? link[1] || link[2] : raw);
    const phrase = literal(text);
    const keys = terms(text);
    const needle = phrase.split(' ').filter(t=>!stop.has(t));
    const weights = new Map();
    for (const t of keys) {
      if (!df.has(t)) continue;
      // Overlapping character pairs should not outweigh a rarer whole concept.
      const scale = /^\p{Script=Han}/u.test(t) ? Math.min(1, t.length/5) : 1;
      weights.set(t,scale*(Math.log((docs.length+1)/(df.get(t)+0.5))+0.15));
    }
    // Ignore generic matches when all of the query's subject words are unknown.
    if (!ids.length && keys.size>weights.size &&
        [...weights.keys()].every(t=>t==='quantum' || t==='量子')) return [];
    // Count translated concepts once; the original Han words and pairs still
    // contribute to the term score but would double count coverage.
    const concepts = [...weights.keys()].filter(t=>!/^\p{Script=Han}/u.test(t));
    const hits = [];
    for (const d of docs) {
      if (area.value && d.row.dataset.field!==area.value) continue;
      if (!ids.every(id=>d.roles.has(id))) continue;
      if (!raw) { hits.push({d,score:0}); continue; }
      let score=0, matched=0;
      for (const [key,weight] of weights) {
        if (d.words.has(key)) {
          matched++;
          score += weight * (d.primary.has(key) ? 3 : 1);
        }
      }
      // A concentrated match in the abstract should beat scattered topic
      // terms. Compare relative coverage over terms that occur in the archive.
      if (!ids.length && concepts.length>=3) {
        score *= concepts.filter(t=>d.words.has(t)).length / concepts.length;
      }
      // A multiword phrase can normalize to a single concept (e.g. PEPS).
      if (matched && needle.length>=3) score *= phraseWeight(d.tokens,needle);
      const exact = phrase && (phrase===literal(d.row.id) || d.labels.includes(phrase));
      if (exact) score += 100;
      else if (phrase.length>=4 && d.labels.some(s=>s.includes(phrase))) score += 4;
      // IDs determine membership; text only breaks ties among their records.
      if (ids.length) {
        for (const id of ids) {
          const {role,titleWords} = d.roles.get(id);
          // For a shared citation prefer the closer subject when no other
          // keywords were supplied. Preserve the full set of linked papers.
          if (!keys.size && titleWords.size) {
            for (const t of titleWords) if (d.primary.has(t)) score += 0.5 / titleWords.size;
          }
          if (role==='Edition' || role==='Original question') score += 1;
        }
      } else if (!exact) {
        if (!matched || (weights.size>=4 && matched<2)) continue;
      }
      const matches = ids.flatMap(id => {
        const {key,role} = d.roles.get(id);
        if (d.fieldText.includes(key)) {
          return ['Topic','Collection','Collection item'].includes(role) ? [] : [role];
        }
        return [key+' ('+role+')'];
      });
      hits.push({d,score,matches});
    }
    hits.sort((a,b)=>b.score-a.score || a.d.ordinal-b.d.ordinal);
    if (raw && !ids.length && hits.length && weights.size>1) {
      const threshold = hits[0].score * (weights.size>=3 ? 0.42 : 0.25);
      return hits.filter(h=>h.score>=threshold);
    }
    return hits;
  }

  let previous = docs.map(d=>d.ordinal).join(',');
  function filterPapers() {
    const raw = input.value.trim();
    const hits = rank(raw);
    const visible = new Set(hits.map(h=>h.d));
    for (const d of docs) d.row.hidden = !visible.has(d);
    for (const {d,matches} of hits) {
      const label = matches?.length ? d.fieldText+' · '+matches.join(' · ') : d.fieldText;
      if (d.field.textContent!==label) d.field.textContent = label;
    }
    // Move only visible rows, and restore catalog order on clear or field change.
    const order = hits.map(h=>h.d.ordinal).join(',');
    if (previous!==order) {
      for (const {d} of hits) end.before(d.row);
      previous = order;
    }
    count.textContent = '('+hits.length+')';
    end.hidden = hits.length>0;
  }
  input.value = new URLSearchParams(location.search).get('q') || '';
  function update() {
    filterPapers();
    const url = new URL(location.href);
    url.hash = '';
    if (input.value.trim()) url.searchParams.set('q',input.value.trim());
    else url.searchParams.delete('q');
    history.replaceState(null,'',url);
  }
  form.addEventListener('submit',e=>{e.preventDefault();update();});
  input.addEventListener('input',update);
  area.addEventListener('change',filterPapers);
  window.addEventListener('pageshow',filterPapers);
  filterPapers();
})();
