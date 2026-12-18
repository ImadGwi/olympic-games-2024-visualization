'use strict';

/* =========================================================================
   Sidebar, inspector, tabs, search and application bootstrap
   ========================================================================= */

const SEARCH_INDEX = {};
const ROLE_LABELS = {
  primary_key: 'PK',
  primary_key_component: 'PK part',
  foreign_key: 'FK',
  foreign_key_component: 'FK part',
};

function updateHeaderAndStats() {
  const ds = SCHEMA.dataset;
  const sm = SCHEMA.summary;
  const pkCount = Object.values(OBJECTS).filter(o => o.primary_key).length;
  const headerMeta = $('#headerMeta');
  if (headerMeta) headerMeta.textContent = `${ds.name} · source v27 · updated 2024-08-27`;
  const sourceLink = $('#sourceLink');
  if (sourceLink) sourceLink.href = ds.source_url;
  const license = $('#licenseLabel');
  if (license) license.textContent = ds.license;

  const set = (id, text) => { const el = document.getElementById(id); if (el) el.textContent = text; };
  set('statFiles', fmt(sm.object_count));
  set('statFilesSub', `${sm.core_object_count} core · ${sm.result_object_count} results`);
  set('statRows', fmt(sm.total_rows));
  set('statCols', fmt(sm.total_columns));
  set('statColsSub', `${pkCount} files with a PK`);
  set('statFks', fmt(sm.fk_entries));
  set('statFksSub', `${fmt(sm.fk_verified)} verified · ${fmt(sm.fk_partial)} partial`);
  set('statLow', fmt(sm.low_cardinality_attributes));
  set('statLowSub', '≤ 12 distinct values listed');
  document.title = `${ds.name} — Relational Schema Explorer`;
}

function buildSidebar() {
  for (const id of OBJ_IDS) {
    const o = OBJECTS[id];
    const parts = [id, baseName(id), o.description];
    for (const [col, a] of Object.entries(o.attributes)) {
      parts.push(col, a.description || '');
    }
    for (const vals of Object.values(o.low_cardinality_values || {})) {
      for (const v of vals) parts.push(typeof v === 'string' ? v : JSON.stringify(v));
    }
    SEARCH_INDEX[id] = parts.join(' ').toLowerCase();
  }

  const groups = [['Core files', CORE_IDS], ['Sport result files', RESULT_IDS]];
  let html = '';
  for (const [title, ids] of groups) {
    html += `<div class="side-group"><div class="side-group-title"><span>${esc(title)}</span><span>${ids.length}</span></div>`;
    for (const id of ids) {
      const o = OBJECTS[id];
      const name = o.domain === 'results' ? baseName(id) : id;
      html += `<button class="file-item" data-id="${esc(id)}" data-search="${esc(SEARCH_INDEX[id])}" title="${esc(id)}">` +
        `<span class="file-dot" style="background:${accentFor(id)}"></span>` +
        `<span class="file-name">${esc(name)}</span>` +
        `<span class="file-rows">${fmt(o.row_count)}</span></button>`;
    }
    html += '</div>';
  }
  html += '<div class="side-empty" id="sideEmpty" hidden>No files or attributes match your search.</div>';
  els.fileList.innerHTML = html;
  filterSidebar();
}

function filterSidebar() {
  const q = els.search.value.trim().toLowerCase();
  state.query = q;
  const tokens = q.split(/\s+/).filter(Boolean);
  const matches = new Set();

  els.fileList.querySelectorAll('.file-item').forEach(item => {
    const hay = item.dataset.search || '';
    const ok = tokens.every(t => hay.includes(t));
    item.hidden = !ok;
    if (ok) matches.add(item.dataset.id);
  });
  els.fileList.querySelectorAll('.side-group').forEach(group => {
    const any = group.querySelector('.file-item:not([hidden])');
    group.hidden = !any;
  });
  const empty = document.getElementById('sideEmpty');
  if (empty) empty.hidden = matches.size > 0;
  state.matches = matches;
  els.searchStatus.textContent = q
    ? `${matches.size} matching file${matches.size === 1 ? '' : 's'} · includes attribute names`
    : `${OBJ_IDS.length} files · ${fmt(SCHEMA.summary.fk_entries)} FK entries`;
  applySearchHits();
}

function updateSidebarSelection() {
  let selectedEl = null;
  els.fileList.querySelectorAll('.file-item').forEach(el => {
    const on = el.dataset.id === state.selected && !el.hidden;
    el.classList.toggle('selected', on);
    if (on) selectedEl = el;
  });
  if (selectedEl) {
    const list = els.fileList;
    const top = selectedEl.offsetTop;
    if (top < list.scrollTop + 20 || top + selectedEl.offsetHeight > list.scrollTop + list.clientHeight - 20) {
      list.scrollTop = Math.max(0, top - list.clientHeight / 2);
    }
  }
}

/* ------------------------------------------------------------------ selection */

function selectObject(id, opts = {}) {
  if (!OBJECTS[id]) return;
  if (opts.tab) state.tab = opts.tab;
  state.fkFocus = opts.fkIds || null;

  if (state.view === 'core' && OBJECTS[id].domain === 'results') {
    state.selected = id;
    setView('all');
  } else {
    state.selected = id;
    applyHighlight();
  }
  renderInspector();
  updateSidebarSelection();
  document.body.classList.add('inspector-open');
  if (window.matchMedia('(max-width: 900px)').matches) document.body.classList.remove('files-open');
}

function clearSelection() {
  state.selected = null;
  state.fkFocus = null;
  document.body.classList.remove('inspector-open');
  if (window.matchMedia('(max-width: 900px)').matches) document.body.classList.remove('files-open');
  renderInspector();
  updateSidebarSelection();
  applyHighlight();
}

/* ------------------------------------------------------------------ inspector shell */

function renderInspector() {
  if (!state.selected || !OBJECTS[state.selected]) {
    els.inspectorContent.innerHTML = renderOverview();
    return;
  }
  const id = state.selected;
  const o = OBJECTS[id];
  const tabs = [
    { id: 'schema', label: 'Schema', count: Object.keys(o.attributes).length, title: 'Attributes, types, samples and column groups' },
    { id: 'links', label: 'Links', count: o.foreign_keys.length, title: 'Outgoing foreign keys and files referencing this one' },
    { id: 'values', label: 'Values', count: Object.keys(o.low_cardinality_values || {}).length, title: 'All distinct values for low-cardinality attributes' },
    { id: 'notes', label: 'Notes', count: o.notes.length, title: 'Object-specific caveats' },
  ];
  if (!tabs.some(t => t.id === state.tab)) state.tab = 'schema';
  const body = state.tab === 'links' ? renderLinksTab(o, id)
    : state.tab === 'values' ? renderValuesTab(o)
    : state.tab === 'notes' ? renderNotesTab(o)
    : renderSchemaTab(o);

  const pkPill = o.primary_key
    ? `<span class="pill pk">PK · ${esc(o.primary_key.join(', '))}</span>`
    : `<span class="pill nopk">No primary key</span>`;
  const tabsHtml = tabs.map(t =>
    `<button class="tab-btn${t.id === state.tab ? ' active' : ''}" data-tab="${t.id}" role="tab" ` +
    `aria-selected="${t.id === state.tab}" title="${esc(t.title)}">${t.label}<span class="tab-count">${t.count}</span></button>`
  ).join('');

  els.inspectorContent.innerHTML =
    `<div class="insp-top">` +
      `<button class="insp-close" id="inspClose" title="Close details" aria-label="Close details">×</button>` +
      `<div class="insp-badges">` +
        `<span class="pill domain-${o.domain}">${o.domain === 'core' ? 'CORE FILE' : 'RESULT FILE'}</span>` +
        pkPill +
        (o.foreign_keys.length ? `<span class="pill neutral">${o.foreign_keys.length} FK${o.foreign_keys.length === 1 ? '' : 's'}</span>` : '') +
      `</div>` +
      `<h2 class="insp-title">${esc(id)}</h2>` +
      `<p class="insp-desc">${inlineMd(o.description)}</p>` +
      `<div class="insp-facts">` +
        `<span><b>${fmt(o.row_count)}</b> rows</span>` +
        `<span><b>${Object.keys(o.attributes).length}</b> columns</span>` +
        `<span><b>${o.foreign_keys.length}</b> outgoing FK${o.foreign_keys.length === 1 ? '' : 's'}</span>` +
        `<span><b>${Object.keys(o.low_cardinality_values || {}).length}</b> low-card attrs</span>` +
      `</div>` +
    `</div>` +
    `<div class="insp-tabs" role="tablist">${tabsHtml}</div>` +
    `<div class="insp-body">${body}</div>`;

  if (state.fkFocus && state.fkFocus.length) {
    const first = els.inspectorContent.querySelector('.fk-focus');
    if (first) els.inspectorContent.scrollTop = Math.max(0, first.offsetTop - 88);
  }
}

/* ------------------------------------------------------------------ overview */

function renderOverview() {
  const sm = SCHEMA.summary;
  const ds = SCHEMA.dataset;
  const refCounts = new Map();
  for (const o of Object.values(OBJECTS)) {
    for (const fk of o.foreign_keys) {
      const t = fk.references.object;
      refCounts.set(t, (refCounts.get(t) || 0) + 1);
    }
  }
  const top = Array.from(refCounts.entries()).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, 6);
  const quick = ['events.csv', 'nocs.csv', 'athletes.csv', 'teams.csv', 'medals.csv', 'results/Swimming.csv'];
  const quickHtml = quick.map(id => {
    const label = id.startsWith('results/') ? baseName(id) : id;
    return `<button class="chip-btn" data-goto="${esc(id)}">${esc(label)}</button>`;
  }).join('');
  const topHtml = top.map(([id, c]) =>
    `<button class="rank-row" data-goto="${esc(id)}"><span class="rank-name">${esc(id)}</span>` +
    `<span class="rank-count">${c} FK${c === 1 ? '' : 's'}</span></button>`
  ).join('');

  return `<div class="overview">` +
    `<div class="ov-kicker">Interactive schema</div>` +
    `<h2 class="ov-title">Explore the Paris 2024 data model</h2>` +
    `<p class="ov-sub">Click any table or edge in the diagram to inspect attributes, sample values, keys and low-cardinality values. ` +
      `Search on the left also matches attribute names (try <code>height</code>, <code>discipline</code> or <code>medal</code>).</p>` +
    `<div class="ov-actions">${quickHtml}</div>` +
    `<div class="sec-title"><span>Most referenced files</span><span class="sec-count">by FK entries</span></div>` +
    topHtml +
    `<div class="ov-box">` +
      `<b>How to read the diagram.</b><br>` +
      `<div class="ov-legend-line"><span class="line"></span><span>Solid teal edge = verified foreign key (every non-null value matched).</span></div>` +
      `<div class="ov-legend-line"><span class="line partial"></span><span>Dashed amber edge = partial / soft FK with documented exceptions.</span></div>` +
      `<div style="margin-top:6px">Arrows point from the referencing file to the referenced file. In <b>All files</b>, the 45 sport result files ` +
      `sit on an outer ring around the core tables; parallel relationships are bundled per pair — click an edge or open <b>Links</b> for every FK entry.</div>` +
    `</div>` +
    `<div class="ov-box"><b>Snapshot.</b> ${sm.object_count} CSV files (${sm.core_object_count} core + ${sm.result_object_count} results) · ` +
      `${fmt(sm.total_rows)} rows · ${fmt(sm.total_columns)} attributes · ${sm.fk_entries} FK entries ` +
      `(${sm.fk_verified} verified, ${sm.fk_partial} partial) · ${sm.low_cardinality_attributes} attributes with ≤ 12 distinct values listed.</div>` +
    `<div class="ov-foot">Source: ${esc(ds.source_url)} · license ${esc(ds.license)} · generated ${esc(ds.generated_on)}. ` +
      `Full canonical JSON in <a href="schema.json">schema.json</a>; narrative schema in <a href="schema.md">schema.md</a>.</div>` +
  `</div>`;
}

/* ------------------------------------------------------------------ tabs */

function renderSchemaTab(o) {
  let h = '';
  const gkeys = Object.keys(o.column_groups || {});
  if (gkeys.length) {
    h += `<div class="sec-title"><span>Column groups</span><span class="sec-count">${gkeys.length}</span></div>`;
    h += `<div class="sec-hint">Columns in a group describe the same concept. The sample is one real row's values joined by <code>|</code> in column order.</div>`;
    for (const key of gkeys) {
      const cols = key.split('|');
      const sample = o.column_groups[key];
      const desc = (o.column_group_descriptions || {})[key] || '';
      h += `<div class="group-card">` +
        `<div class="group-key">${cols.map(c => `<code>${esc(c)}</code>`).join('<span class="pipe"> | </span>')}</div>` +
        `<div class="group-sample">${esc(sample)}</div>` +
        (desc ? `<div class="group-desc">${inlineMd(desc)}</div>` : '') +
      `</div>`;
    }
  }
  h += `<div class="sec-title"><span>Attributes</span><span class="sec-count">${Object.keys(o.attributes).length}</span></div>`;
  for (const [col, a] of Object.entries(o.attributes)) h += renderAttr(col, a);
  return h;
}

function renderAttr(col, a) {
  const typeCls = a.type === 'array' ? 'type-array' : '';
  let tags = `<span class="tag type ${typeCls}">${esc(a.type)}</span>`;
  if (a.format) tags += `<span class="tag fmt">${esc(a.format)}</span>`;
  if (a.unit) tags += `<span class="tag unit">${esc(a.unit)}</span>`;
  if (a.key_role) {
    const isPk = a.key_role.indexOf('primary') === 0;
    tags += `<span class="tag ${isPk ? 'pk' : 'fk'}">${esc(ROLE_LABELS[a.key_role] || a.key_role)}</span>`;
  }
  if (a.nullable) tags += `<span class="tag nullable">nullable</span>`;
  if (a.unique) tags += `<span class="tag unique">unique</span>`;
  if (a.complex) tags += `<span class="tag complex" title="${esc(a.csv_storage || 'Special handling required — see description')}">complex</span>`;

  let raw;
  if (a.value === null || a.value === undefined) raw = 'null';
  else if (typeof a.value === 'string') raw = JSON.stringify(a.value);
  else raw = JSON.stringify(a.value);
  const shown = raw.length > 92 ? raw.slice(0, 89) + '…' : raw;
  return `<div class="attr">` +
    `<div class="attr-top"><span class="attr-pos" title="1-based column position">${a.position}</span>` +
      `<code class="attr-name">${esc(col)}</code>${tags}</div>` +
    `<div class="attr-desc">${inlineMd(a.description)}</div>` +
    `<div class="attr-foot"><span>distinct <b>${fmt(a.distinct_count)}</b></span>` +
      `<span>nulls <b>${fmt(a.null_count)}</b></span>` +
      `<span>sample <code class="sample-code" title="${esc(raw)}">${esc(shown)}</code></span></div>` +
  `</div>`;
}

function renderLinksTab(o, id) {
  let h = '';
  if (!o.foreign_keys.length) {
    h += `<div class="empty-note">This file declares no outgoing relationships. It can still be referenced by other files — see below.</div>`;
  }
  for (const fk of o.foreign_keys) {
    const ref = fk.references;
    const integ = fk.integrity;
    const pct = integ.total ? Math.round((integ.matched / integ.total) * 100) : 0;
    const unit = integ.unit.replace(/_/g, ' ');
    const focus = state.fkFocus && state.fkFocus.includes(fk.id) ? ' fk-focus' : '';
    const cond = fk.condition ? `<div><span class="fk-cond">when ${esc(fk.condition)}</span></div>` : '';
    const unmatched = fk.unmatched_examples && fk.unmatched_examples.length
      ? `<div class="unmatched">Unmatched examples: ${fk.unmatched_examples.map(x => `<span class="ex-chip">${esc(x)}</span>`).join('')}</div>`
      : '';
    const extra = integ.unmatched ? ` · ${fmt(integ.unmatched)} unmatched` : '';
    h += `<div class="fk ${fk.status}${focus}" data-fk-id="${esc(fk.id)}">` +
      `<div class="fk-head"><code>${esc(fk.columns.join(' + '))}</code> <span class="fk-arrow">→</span> ` +
        `<button class="ref-btn" data-goto="${esc(ref.object)}" title="Open ${esc(ref.object)}">${esc(ref.object)}</button>` +
        `<code>.${esc(ref.columns.join(' + '))}</code></div>` +
      `<div class="fk-tags">` +
        `<span class="pill ${fk.status}">${fk.status === 'verified' ? '✓ verified' : '⚠ partial'}</span>` +
        `<span class="pill ${fk.kind === 'lookup' ? 'lookup' : 'neutral'}">${fk.kind === 'lookup' ? 'lookup' : 'foreign key'}</span>` +
        `<span class="pill neutral">${esc(fk.relationship.replace(/_/g, ' '))}</span>` +
        (fk.list_valued ? `<span class="pill neutral">list-valued</span>` : '') +
        (fk.condition ? `<span class="pill neutral">conditional</span>` : '') +
      `</div>` +
      `<div class="integrity"><div class="bar"><span style="width:${pct}%"></span></div>` +
        `<div class="integrity-text">${fmt(integ.matched)} / ${fmt(integ.total)} ${esc(unit)}${esc(extra)}</div></div>` +
      cond +
      `<p class="fk-desc">${inlineMd(fk.description)}</p>` +
      unmatched +
    `</div>`;
  }

  const incoming = new Map();
  for (const [srcId, src] of Object.entries(OBJECTS)) {
    for (const fk of src.foreign_keys) {
      if (fk.references.object !== id) continue;
      if (!incoming.has(srcId)) incoming.set(srcId, []);
      incoming.get(srcId).push(fk);
    }
  }
  if (incoming.size) {
    const rows = Array.from(incoming.entries()).sort((a, b) => b[1].length - a[1].length || a[0].localeCompare(b[0]));
    const coreRows = rows.filter(([srcId]) => OBJECTS[srcId].domain === 'core');
    const resultRows = rows.filter(([srcId]) => OBJECTS[srcId].domain === 'results');
    const incomingRow = ([srcId, fks]) => {
      const status = fks.some(f => f.status !== 'verified') ? 'partial' : 'verified';
      return `<div class="incoming-row"><button class="ref-btn" data-goto="${esc(srcId)}" title="Open ${esc(srcId)}">${esc(srcId)}</button>` +
        `<span class="incoming-n"><span class="pill ${status}">${status === 'verified' ? 'verified' : 'partial'}</span> ×${fks.length}</span></div>`;
    };
    h += `<div class="sec-title" style="margin-top:18px"><span>Referenced by</span><span class="sec-count">${incoming.size} file${incoming.size === 1 ? '' : 's'}</span></div>`;
    h += `<div class="sec-hint">Grouped by referencing file. Open a file to see every FK entry and its columns.</div>`;
    h += coreRows.map(incomingRow).join('');
    if (resultRows.length) {
      const links = resultRows.reduce((n, [, fks]) => n + fks.length, 0);
      h += `<details class="incoming-details"><summary>${resultRows.length} sport result file${resultRows.length === 1 ? '' : 's'} (${links} link${links === 1 ? '' : 's'})</summary>` +
        resultRows.map(incomingRow).join('') + `</details>`;
    }
  }
  return h;
}

function renderValuesTab(o) {
  const entries = Object.entries(o.low_cardinality_values || {});
  if (!entries.length) {
    return `<div class="empty-note">No attribute has ≤ 12 distinct non-null values. Distinct counts and a sample value for every attribute are in the Schema tab.</div>`;
  }
  let h = `<div class="sec-hint">Every distinct non-null value is listed for attributes with ≤ 12 distinct values (${entries.length} in this file). Values are sorted; nulls are not listed.</div>`;
  for (const [col, vals] of entries) {
    const a = o.attributes[col];
    const chips = vals.map(v => {
      const text = typeof v === 'string' ? v : JSON.stringify(v);
      return `<span class="chip" title="${esc(text)}">${esc(text)}</span>`;
    }).join('');
    h += `<div class="val-block">` +
      `<div class="val-head"><span class="val-name">${esc(col)}</span>` +
        `<span class="tag type ${a.type === 'array' ? 'type-array' : ''}">${esc(a.type)}</span>` +
        (a.format ? `<span class="tag fmt">${esc(a.format)}</span>` : '') +
        `<span class="val-count">${vals.length} value${vals.length === 1 ? '' : 's'}</span></div>` +
      `<div class="chips">${chips}</div></div>`;
  }
  return h;
}

function renderNotesTab(o) {
  if (!o.notes || !o.notes.length) return `<div class="empty-note">No object-specific notes. Global data-quality notes are in schema.md and schema.json.</div>`;
  return `<ul class="notes-list">${o.notes.map(n => `<li class="note-item">${inlineMd(n)}</li>`).join('')}</ul>`;
}

/* ------------------------------------------------------------------ UI events */

function bindUiEvents() {
  els.fileList.addEventListener('click', e => {
    const item = e.target.closest ? e.target.closest('.file-item') : null;
    if (item) selectObject(item.dataset.id);
  });

  els.search.addEventListener('input', filterSidebar);

  els.inspectorContent.addEventListener('click', e => {
    if (e.target.closest('#inspClose')) { clearSelection(); return; }
    const goto = e.target.closest('[data-goto]');
    if (goto) { selectObject(goto.dataset.goto); return; }
    const tab = e.target.closest('[data-tab]');
    if (tab) {
      state.tab = tab.dataset.tab;
      state.fkFocus = null;
      renderInspector();
    }
  });

  els.filesToggle.addEventListener('click', () => {
    if (window.matchMedia('(max-width: 900px)').matches) document.body.classList.toggle('files-open');
    else document.body.classList.toggle('sidebar-closed');
  });
  els.sideClose.addEventListener('click', () => document.body.classList.remove('files-open'));

  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    if (document.body.classList.contains('files-open')) document.body.classList.remove('files-open');
    else if (state.selected) clearSelection();
  });
}

function init() {
  updateHeaderAndStats();
  buildSidebar();
  bindDiagramEvents();
  bindUiEvents();
  renderInspector();
  setView('core');
  updateSidebarSelection();
}

init();
