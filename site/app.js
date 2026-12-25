// Draws the interactive page from the CSV files in data/. No libraries.
const REPO = 'https://github.com/closeofbusiness/AI-Productive-Bubble/blob/main/';
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

function parseCSV(t) {
  const rows = []; let row = [], cell = '', quoted = false;
  for (let i = 0; i < t.length; i++) {
    const c = t[i];
    if (quoted) {
      if (c !== '"') cell += c;
      else if (t[i + 1] === '"') { cell += '"'; i++; }
      else quoted = false;
    } else if (c === '"') quoted = true;
    else if (c === ',') { row.push(cell); cell = ''; }
    else if (c === '\n') { row.push(cell); rows.push(row); row = []; cell = ''; }
    else if (c !== '\r') cell += c;
  }
  if (cell || row.length) { row.push(cell); rows.push(row); }
  const head = rows.shift();
  return rows.filter(r => r.length === head.length).map(r => Object.fromEntries(head.map((k, i) => [k, r[i]])));
}
const load = n => fetch(`data/${n}.csv`).then(r => { if (!r.ok) throw new Error(n); return r.text(); }).then(parseCSV);

// formats
const pc = v => { const n = v * 100; return (n < 10 && n % 1 > 0.05 ? n.toFixed(1) : Math.round(n)) + '%'; };
const usd = v => '$' + (v >= 1000 ? Math.round(v).toLocaleString('en') : v.toFixed(2));
const times = v => (v >= 10 ? Math.round(v) : v.toFixed(1)) + '×';
const day = s => new Date(s + 'T12:00:00Z').toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' });

// tooltip
const tip = $('#tip');
function showTip(e, html) {
  tip.innerHTML = html; tip.classList.add('s');
  const b = tip.getBoundingClientRect();
  let x = e.clientX + 14, y = e.clientY + 14;
  if (x + b.width > innerWidth - 8) x = Math.max(8, e.clientX - b.width - 14);
  if (y + b.height > innerHeight - 8) y = Math.max(8, e.clientY - b.height - 14);
  tip.style.left = x + 'px'; tip.style.top = y + 'px';
}
const hideTip = () => tip.classList.remove('s');
addEventListener('scroll', hideTip, { passive: true });
function hover(el, html) {
  el.addEventListener('pointermove', e => showTip(e, html));
  el.addEventListener('pointerdown', e => showTip(e, html));
  el.addEventListener('pointerleave', hideTip);
}
const segmented = (id, fn) => $$(id + ' button').forEach(b => b.onclick = () => {
  $$(id + ' button').forEach(x => x.setAttribute('aria-pressed', x === b)); fn(b.dataset.v);
});

const EVENTS = {
  'threshold': 'A price or quality threshold is met', 'second unlock': 'A second barrier falls',
  'named purchase': 'A named sale happens', 'beneficiary holds rent': 'Who holds the gain',
  'AI saving reaches cut': 'AI saves enough to matter', 'other': 'Other'
};
const NOTES = {
  H01: 'H01_Canals', H02: 'H02_UK_Railway_Mania', H03: 'H03_US_Railroads', H04: 'H04_Steamships_Refrigeration', H05: 'H05_Bicycles',
  H06: 'H06_Printing', H07: 'H07_Telegraph', H08: 'H08_Radio', H09: 'H09_Electricity', H10: 'H10_Fibre_Telecom', H11: 'H11_Rubber',
  H12: 'H12_Petroleum', H13: 'H13_Agri_Bio_Tulips'
};

function drawRace(eps, fib, ai) {
  const fx = v => 150 + v / 42 * 440, fy = v => 40 + (2 - Math.log10(v)) / 3.5 * 340;
  const text = (x, y, s, o = {}) => `<text x="${x}" y="${y}" text-anchor="${o.a || 'start'}" style="fill:${o.c || '#A9B6C8'};font-size:${o.z || 14}px;font-weight:${o.w || 400}">${s}</text>`;
  let s = text(0, 10, 'Price of the input each boom made cheap (start = 100, log scale)');
  for (const v of [100, 10, 1, 0.1]) s += `<line x1="150" x2="590" y1="${fy(v)}" y2="${fy(v)}" stroke="#fff" opacity=".1"/>` + text(602, fy(v) + 5, v);
  for (const v of [0, 10, 20, 30, 40]) s += text(fx(v), 414, v ? v + ' years' : 'Start', { a: 'middle' });
  const label = { H02: ['UK rail', -2, -12], H03: ['US rail', 10, 5], H04: ['Shipping', 10, 5], H07: ['Telegraph', 8, 20], H11: ['Rubber', 12, 7], H12: ['Crude oil', 12, 6], H15a: ['Ethane', 12, -3] };
  const lines = [];
  for (const e of eps) {
    if (!label[e.id] || !+e.price_span_years) continue;
    const fall = e.price_from / e.price_to, yrs = +e.price_span_years, rate = fall ** (1 / yrs);
    lines.push({ pts: [[0, 100], [yrs, 100 / fall]], c: '#6AA9E0', w: 2.5, l: label[e.id],
      h: `<b>${esc(e.input)}</b><br>${times(fall)} cheaper, ${esc(e.price_years)}<br>On average ${rate < 1.1 ? rate.toFixed(2) + '×' : times(rate)} cheaper a year` });
  }
  const t0 = +fib[0].transit_usd_per_mbps_month;
  lines.push({ pts: fib.map(r => [r.year - fib[0].year, 100 * r.transit_usd_per_mbps_month / t0]), c: '#F5F1E8', w: 4, l: ['Internet transit', 14, 2],
    h: '<b>US internet transit</b>, $ per Mbps-month<br>' + fib.map(r => `${r.year}: $${(+r.transit_usd_per_mbps_month).toLocaleString('en')}`).join('<br>') });
  const pace = +ai[0].times_cheaper_per_year;
  lines.push({ pts: [[0, 100], [1, 100 / pace]], c: '#E9B765', w: 6, big: 1, l: [`AI: ${pace}× in a year`, -16, 6], a: 'end',
    h: `<b>AI at a fixed level of performance</b><br>About ${pace}× cheaper a year on average: about 75× for a level just reached, 4.7× two years later. This is a current pace; the other lines are completed falls.<br>Source: Epoch AI, 22 Sep 2026` });
  lines.forEach((l, i) => {
    const d = 'M' + l.pts.map(p => fx(p[0]).toFixed(1) + ' ' + fy(p[1]).toFixed(1)).join('L'), z = l.pts.at(-1);
    s += `<g class="ln" data-i="${i}"><path d="${d}" fill="none" stroke="${l.c}" stroke-width="${l.w}" stroke-linecap="round" stroke-linejoin="round"/>`
      + `<path d="${d}" fill="none" stroke="transparent" stroke-width="16"/><circle cx="${fx(z[0])}" cy="${fy(z[1])}" r="${l.big ? 8 : 5}" fill="${l.c}"/>`
      + text(fx(z[0]) + l.l[1], fy(z[1]) + l.l[2], l.l[0], { c: l.big ? '#E9B765' : '#DCE7F3', a: l.a, w: l.w > 3 ? 700 : 500, z: l.big ? 17 : 14.5 }) + '</g>';
  });
  $('#race').innerHTML = s;
  const groups = $$('#race .ln');
  groups.forEach(g => {
    hover(g, lines[g.dataset.i].h);
    g.onpointerenter = () => groups.forEach(x => x.style.opacity = x === g ? 1 : 0.25);
    g.onpointerleave = () => groups.forEach(x => x.style.opacity = 1);
  });
}

function drawTimeline(eps) {
  const X = v => v <= 1650 ? (v - 1450) / 200 * 22 : 27 + (v - 1785) / 241 * 73, grid = [1450, 1800, 1850, 1900, 1950, 2000];
  let s = `<div class="row axis"><b></b><div class="track">${grid.map(v => `<span style="left:${X(v)}%">${v}</span>`).join('')}</div><span></span></div>`, recent = false;
  for (const e of eps) {
    if (e.studied_in_depth === 'no' && !recent) { recent = true; s += '<p class="lbl">Recent cases: the 4 of 9 scouted more lightly that founded one</p>'; }
    const bars = e.bars.split(';').map(b => b.split('-').map(Number)).map(([a, z]) => `<i style="left:${Math.min(X(a), 98.5)}%;width:${X(z) - X(a)}%"></i>`).join('');
    s += `<button class="row ${e.founded_new_business === 'no' ? 'no' : ''}" aria-expanded="false" data-id="${e.id}"><b>${esc(e.episode)}</b>`
      + `<span class="track">${grid.map(v => `<em style="left:${X(v)}%"></em>`).join('')}${bars}</span><span class="out">${esc(e.what_was_founded)}</span></button>`;
  }
  $('#tl').innerHTML = s;
  $$('#tl button').forEach(b => b.onclick = () => {
    const e = eps.find(x => x.id === b.dataset.id), open = b.getAttribute('aria-expanded') === 'true';
    $$('#tl .more').forEach(m => m.remove());
    $$('#tl button').forEach(x => x.setAttribute('aria-expanded', 'false'));
    if (open) return;
    b.setAttribute('aria-expanded', 'true');
    const m = document.createElement('div'); m.className = 'more';
    const price = e.input
      ? `${esc(e.input)} went from ${esc(e.price_from)} to ${esc(e.price_to)} ${esc(e.unit)} (${esc(e.price_years)}): ${times(e.price_from / e.price_to)} cheaper.`
      : 'No single price series is in the data file for this boom.';
    m.innerHTML = `<p><b>${esc(e.period)}.</b> ${price}</p><p><a href="${REPO}research/episodes/${NOTES[e.id] || 'H15_Scout_Missing_Episodes'}.md">Research notes and sources</a></p>`;
    b.after(m);
  });
}

function drawFibre(fib) {
  const hrs = $('#hrs'), fee = $('#fee');
  const draw = () => {
    const H = +hrs.value, F = +fee.value, c = fib.map(r => ({ y: r.year, v: r.transit_usd_per_mbps_month * 3 * H / 720 })), max = Math.max(c[0].v, F) * 1.02;
    $('#hv').textContent = H + ' hours'; $('#fv').textContent = usd(F);
    $('#bars').innerHTML = '<p class="lbl" style="margin-top:0">Cost to deliver a month of viewing to one subscriber</p>'
      + c.map(r => `<div class="bar ${r.v > F ? 'hi' : ''}"><span>${r.y}</span><div class="bw"><i style="width:${r.v / max * 100}%"></i><u style="left:${F / max * 100}%"></u></div><b>${usd(r.v)}</b></div>`).join('')
      + '<p class="hint">Dashed line: the monthly fee. Red: delivery alone costs more than the fee.</p>';
    const ok = c.find(r => r.v < F);
    $('#fsay').innerHTML = ok ? `Of these four years, <b>${ok.y}</b> is the first in which delivery costs less than the fee. It takes <b>${pc(ok.v / F)}</b> of it.` : 'In none of these four years does the fee cover delivery.';
  };
  hrs.oninput = fee.oninput = draw;
  $('#freset').onclick = () => { hrs.value = 18; fee.value = 17.99; draw(); };
  draw();
}

function drawIdeas(ch, live) {
  let sel = 'K06', verdict = '';
  const byId = Object.fromEntries(ch.map(c => [c.id, c]));
  $('#ind').innerHTML = '<option value="">All industries</option>' + [...new Set(ch.map(c => c.industry))].sort().map(i => `<option>${esc(i)}</option>`).join('');
  $('#tiles').innerHTML = [...new Set(ch.map(c => c.round))].map(r => {
    const g = ch.filter(x => x.round === r).sort((a, b) => (a.verdict === 'fails') - (b.verdict === 'fails'));
    return `<div class="round"><b>Round ${r}</b><div>${g.map(x => `<button class="tile ${x.verdict === 'fails' ? 'f' : ''}" data-id="${x.id}" aria-label="${esc(`${x.id} ${x.business_idea}, ${x.verdict}`)}">${x.id}</button>`).join('')}</div><b>${g.filter(x => x.verdict === 'passes').length} of ${g.length}</b></div>`;
  }).join('') + '<p class="hint">Filled: passes. Outlined in red: fails. Select one to read about it.</p>';
  const tiles = $$('.tile');
  const card = () => {
    const c = byId[sel], p = c.verdict === 'passes', f = live.filter(x => x.chain === sel);
    tiles.forEach(t => t.classList.toggle('sel', t.dataset.id === sel));
    $('#card').className = 'card' + (p ? '' : ' f');
    $('#card').innerHTML = `<span class="k">${c.id} · ${esc(c.industry)}</span><h3>${esc(c.business_idea)}</h3><b>${p ? 'Passes' : 'Fails'}</b><dl>`
      + (c.new_customer ? `<dt>${p ? 'Who would get in' : 'Who it was meant for'}</dt><dd>${esc(c.new_customer)}</dd>` : '')
      + (c.note ? `<dt>${p ? 'Where it stands' : 'Why it fails'}</dt><dd>${esc(c.note)}</dd>` : '')
      + (f.length ? `<dt>Live draft forecasts (${f.length})</dt>` : '') + '</dl>'
      + (f.length ? `<ul>${f.map(x => `<li>${esc(x.statement)}<div class="pr"><span>Ours <b>${pc(x.p)}</b></span><span>Reference <b>${pc(x.r)}</b></span><span>by ${day(x.resolves_by)}</span></div></li>`).join('')}</ul>` : '');
  };
  const filter = () => {
    const q = $('#q').value.trim().toLowerCase(), ind = $('#ind').value, hits = [];
    tiles.forEach(t => {
      const c = byId[t.dataset.id];
      const ok = (!verdict || c.verdict === verdict) && (!ind || c.industry === ind)
        && (!q || [c.id, c.business_idea, c.industry, c.new_customer, c.note].join(' ').toLowerCase().includes(q));
      t.classList.toggle('off', !ok); t.disabled = !ok;
      if (ok) hits.push(c.id);
    });
    $('#icount').textContent = `${hits.length} of ${ch.length} ideas`;
    if (hits.length && !hits.includes(sel)) { sel = hits[0]; card(); }
  };
  tiles.forEach(t => {
    hover(t, `<b>${esc(byId[t.dataset.id].business_idea)}</b><br>${esc(byId[t.dataset.id].industry)}`);
    t.addEventListener('click', () => {
      sel = t.dataset.id; card(); hideTip();
      if (innerWidth <= 860) $('#card').scrollIntoView({ block: 'start' });
    });
  });
  segmented('#vd', v => { verdict = v; filter(); });
  $('#ind').onchange = $('#q').oninput = filter;
  filter(); card();
}

function drawBlockers(bl) {
  const groups = [['yes', 'Thinking work, where AI could help'], ['partly', 'Partly thinking work'], ['no', 'Physical, legal or market limits']];
  $('#bt').innerHTML = '<thead><tr><th>Blocker</th><th>What removed it elsewhere</th></tr></thead><tbody>' + groups.map(([k, t]) => {
    const r = bl.filter(b => b.ai_can_do_the_work === k);
    return `<tr class="g"><td colspan="2">${t} (${r.length})</td></tr>` + r.map(b => `<tr><td>${esc(b.blocker)}</td><td>${esc(b.removed_elsewhere_by)}</td></tr>`).join('');
  }).join('') + '</tbody>';
}

function drawForecasts(ch, live) {
  const name = Object.fromEntries(ch.map(c => [c.id, c.business_idea]));
  name.Q01 = 'Quality of machine interpreting';
  let side = '';
  $('#et').innerHTML = '<option value="">All types of event</option>' + Object.entries(EVENTS).filter(([k]) => live.some(f => f.event_type === k))
    .map(([k, t]) => `<option value="${k}">${t} (${live.filter(f => f.event_type === k).length})</option>`).join('');
  $('#fi').innerHTML = '<option value="">All ideas</option>' + [...new Set(live.map(f => f.chain))].sort().map(c => `<option value="${c}">${c} ${esc(name[c])}</option>`).join('');
  const X = v => 64 + v * 600, Y = v => 590 - v * 560;
  const draw = () => {
    const F = live.filter(f => (!$('#et').value || f.event_type === $('#et').value) && (!$('#fi').value || f.chain === $('#fi').value)
      && (!side || (side === 'up' ? f.p > f.r : f.p < f.r)));
    let s = `<path d="M${X(0)} ${Y(0)}L${X(1)} ${Y(1)}L${X(1)} ${Y(0)}Z" style="fill:var(--band)"/>`;
    for (const v of [0, 0.25, 0.5, 0.75, 1]) {
      s += `<line x1="${X(0)}" x2="${X(1)}" y1="${Y(v)}" y2="${Y(v)}" style="stroke:var(--hair)"/><text x="54" y="${Y(v) + 5}" text-anchor="end">${v * 100}%</text><text x="${X(v)}" y="612" text-anchor="middle">${v * 100}%</text>`;
    }
    s += `<line x1="${X(0)}" y1="${Y(0)}" x2="${X(1)}" y2="${Y(1)}" style="stroke:var(--axis);stroke-width:2"/><text x="${X(0.5)}" y="636" text-anchor="middle">Reference probability</text>`
      + `<text transform="translate(8 ${Y(0.5)}) rotate(-90)" text-anchor="middle">Our probability</text>`
      + `<text x="${X(0.02)}" y="${Y(0.95)}" style="font-weight:700;fill:var(--ink)">We say more likely</text><text x="${X(0.98)}" y="${Y(0.47)}" text-anchor="end" style="font-weight:700;fill:var(--ink)">We say less likely</text>`;
    const at = {};
    F.forEach(f => (at[f.r + '|' + f.p] ??= []).push(f));
    const dots = Object.values(at).sort((a, b) => b.length - a.length);
    dots.forEach((g, i) => s += `<circle class="dot ${g[0].p > g[0].r ? 'up' : g[0].p < g[0].r ? 'dn' : 'eq'}" data-i="${i}" cx="${X(g[0].r)}" cy="${Y(g[0].p)}" r="${(7.5 * Math.sqrt(g.length)).toFixed(1)}" fill-opacity=".72"/>`);
    $('#sc').innerHTML = s;
    $$('#sc .dot').forEach(d => {
      const g = dots[d.dataset.i];
      hover(d, `Ours <b>${pc(g[0].p)}</b>, reference <b>${pc(g[0].r)}</b>` + g.slice(0, 3).map(f => `<hr><b>${esc(name[f.chain])}</b><br>${esc(f.statement)}`).join('')
        + (g.length > 3 ? `<hr>and ${g.length - 3} more, in the table below` : ''));
    });
    const mean = k => F.reduce((a, f) => a + f[k], 0) / F.length, mp = mean('p'), mr = mean('r');
    $('#sum').innerHTML = F.length
      ? `<div><b>${F.length}</b><span>of ${live.length} live drafts shown</span></div><div><b>${Math.round(mp * 100)}%</b><span>average probability we assign</span></div><div><b>${Math.round(mr * 100)}%</b><span>average reference for the same events</span></div><p>If the references are right, we will score worse than they do.</p>`
      : '<p>No live forecast matches these filters.</p>';
    $('#ft').innerHTML = F.map(f => `<tr><td>${f.id}</td><td><b>${esc(name[f.chain])}.</b> ${esc(f.statement)}</td><td class="num">${pc(f.p)}</td><td class="num">${pc(f.r)}</td><td class="num">${day(f.resolves_by)}</td></tr>`).join('');
  };
  $('#et').onchange = $('#fi').onchange = draw;
  segmented('#side', v => { side = v; draw(); });
  draw();
}

Promise.all(['episodes', 'fibre_streaming', 'ai_price', 'chains', 'blocker_classes', 'forecasts'].map(load)).then(([eps, fib, ai, ch, bl, fc]) => {
  const deep = eps.filter(e => e.studied_in_depth === 'yes'), founded = deep.filter(e => e.founded_new_business === 'yes').length;
  const pass = ch.filter(c => c.verdict === 'passes').length;
  const live = fc.filter(f => f.status_16_nov_2026 === 'live').map(f => ({ ...f, p: +f.probability, r: +f.reference_probability }));
  $('#stats').innerHTML = [[deep.length, 'booms studied in depth'], [`${pass} of ${ch.length}`, 'business ideas pass'], [fc.length, 'dated draft forecasts'], ['31 Jan 2027', 'forecasts lock']]
    .map(([a, b]) => `<div><b>${a}</b><span>${b}</span></div>`).join('');
  $('#h-hist').textContent = `${founded} of ${deep.length} booms studied in depth founded a new business on the input they had made cheap`;
  $('#h-ideas').textContent = `${pass} of ${ch.length} business ideas pass the three tests`;
  if (bl.every(b => b.removed_by_ai === '0')) $('#h-block').textContent = `AI has not yet removed the binding blocker in any of the ${bl.length} classes on record`;
  $('#h-fc').textContent = `${live.filter(f => f.p < f.r).length} of ${live.length} live draft forecasts sit below the reference`;
  $('#fsrc').innerHTML = `Left out: the ${fc.length - live.length} of ${fc.length} drafts that are dropped, proposed for dropping or due to be restated. The statements are shortened; the binding wording, sources and tests are in the <a href="${REPO}09_Forecast_Sheet.md">forecast sheet</a>.`;
  $('#res').textContent = `${fc.filter(f => f.resolves_by === '2028-12-31').length} of ${fc.length} drafts resolve`;
  drawRace(eps, fib, ai); drawTimeline(eps); drawFibre(fib); drawIdeas(ch, live); drawBlockers(bl); drawForecasts(ch, live);
  const left = Math.ceil((Date.UTC(2027, 0, 31) - Date.now()) / 864e5);
  if (left > 0) $('#cd').textContent = `(in ${left} day${left > 1 ? 's' : ''})`;
  const seen = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) $$('nav a').forEach(a => a.classList.toggle('on', a.hash === '#' + e.target.id)); }), { rootMargin: '-30% 0px -60% 0px' });
  $$('section').forEach(x => seen.observe(x));
  document.getElementById(location.hash.slice(1))?.scrollIntoView();
}).catch(e => { console.error(e); $('#err').style.display = 'block'; });
