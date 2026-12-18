
'use strict';

/* =========================================================================
   Core data, layout, SVG diagram rendering, zoom/pan and highlighting
   ========================================================================= */

const OBJECTS = SCHEMA.objects;
const OBJ_IDS = Object.keys(OBJECTS);
const CORE_IDS = OBJ_IDS.filter(id => OBJECTS[id].domain === 'core');
const RESULT_IDS = OBJ_IDS.filter(id => OBJECTS[id].domain === 'results');
const SVG_NS = 'http://www.w3.org/2000/svg';

const $ = (sel, root = document) => root.querySelector(sel);
const fmt = n => Number(n).toLocaleString('en-US');

const state = {
  view: 'core',
  selected: null,
  tab: 'schema',
  query: '',
  matches: new Set(),
  zoom: { k: 1, x: 0, y: 0 },
  fkFocus: null,
  model: null,
  nodeEls: new Map(),
  edgeEls: [],
};

const els = {
  svg: $('#diagram'),
  viewport: $('#viewport'),
  canvasWrap: $('#canvasWrap'),
  zoomLabel: $('#zoomLabel'),
  zoomIn: $('#zoomIn'),
  zoomOut: $('#zoomOut'),
  zoomFit: $('#zoomFit'),
  fileList: $('#fileList'),
  search: $('#search'),
  searchStatus: $('#searchStatus'),
  inspectorContent: $('#inspectorContent'),
  inspector: $('#inspector'),
  partialToggle: $('#partialToggle'),
  viewCaption: $('#viewCaption'),
  viewCoreBtn: $('#viewCoreBtn'),
  viewAllBtn: $('#viewAllBtn'),
  countCore: $('#countCore'),
  countAll: $('#countAll'),
  filesToggle: $('#filesToggle'),
  sideClose: $('#sideClose'),
};

/* Positions in the 1420 x 880 Core ER canvas (node centres). */
const CORE_POS = {
  'schedules.csv':             { x: 395,  y: 72  },
  'events.csv':                { x: 760,  y: 95  },
  'venues.csv':                { x: 1105, y: 135 },
  'athletes.csv':              { x: 115,  y: 190 },
  'teams.csv':                 { x: 395,  y: 285 },
  'coaches.csv':               { x: 115,  y: 380 },
  'nocs.csv':                  { x: 760,  y: 430 },
  'torch_route.csv':           { x: 1235, y: 430 },
  'technical_officials.csv':   { x: 125,  y: 585 },
  'schedules_preliminary.csv': { x: 400,  y: 645 },
  'medals.csv':                { x: 660,  y: 775 },
  'medallists.csv':            { x: 1000, y: 765 },
  'medals_total.csv':          { x: 1200, y: 670 },
};

const CORE_CANVAS = { w: 1420, h: 880 };
const FULL_CANVAS = { w: 2000, h: 1320, cx: 1000, cy: 660 };
const FULL_RING = { outer: { rx: 895, ry: 585 }, inner: { rx: 745, ry: 435 } };

const ACCENTS = {
  'nocs.csv': '#2563eb', 'events.csv': '#2563eb', 'venues.csv': '#2563eb',
  'athletes.csv': '#7c3aed', 'coaches.csv': '#7c3aed', 'technical_officials.csv': '#7c3aed',
  'teams.csv': '#0d9488', 'schedules.csv': '#0d9488', 'schedules_preliminary.csv': '#0d9488',
  'torch_route.csv': '#0d9488',
  'medallists.csv': '#ca8a04', 'medals.csv': '#ca8a04', 'medals_total.csv': '#ca8a04',
};

function esc(s) {
  return String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}
function inlineMd(s) {
  return esc(s).replace(/`([^`]+)`/g, '<code>$1</code>');
}
function baseName(id) {
  return id.split('/').pop().replace(/\.csv$/, '');
}
function accentFor(id) {
  return OBJECTS[id].domain === 'results' ? '#0d9488' : (ACCENTS[id] || '#64748b');
}
function fitLabel(s, max) {
  return s.length > max ? s.slice(0, max - 1).trimEnd() + '…' : s;
}

/* ------------------------------------------------------------------ layouts */

function buildModel(view) {
  const model = { view, width: 0, height: 0, nodes: new Map(), nodeList: [], edges: [] };

  if (view === 'core') {
    model.width = CORE_CANVAS.w;
    model.height = CORE_CANVAS.h;
    for (const id of CORE_IDS) {
      const p = CORE_POS[id];
      if (!p) throw new Error('Missing layout for ' + id);
      const o = OBJECTS[id];
      model.nodes.set(id, {
        id, x: p.x, y: p.y, w: 188, h: 62, domain: 'core', label: id,
        sub: `${fmt(o.row_count)} rows · ${Object.keys(o.attributes).length} cols${o.primary_key ? ' · PK' : ''}`,
      });
    }
    const pairs = new Map();
    for (const id of CORE_IDS) {
      for (const fk of OBJECTS[id].foreign_keys) {
        const tgt = fk.references.object;
        if (!OBJECTS[tgt] || OBJECTS[tgt].domain !== 'core') continue;
        const key = id + '→' + tgt;
        if (!pairs.has(key)) pairs.set(key, { src: id, tgt, fks: [] });
        pairs.get(key).fks.push(fk);
      }
    }
    for (const [key, g] of pairs) {
      g.fks.forEach((fk, i) => {
        model.edges.push({
          key: `${key}#${i}`, src: g.src, tgt: g.tgt, fks: [fk],
          status: fk.status, pairSize: g.fks.length, pairIndex: i,
        });
      });
    }
  } else {
    model.width = FULL_CANVAS.w;
    model.height = FULL_CANVAS.h;
    const { cx, cy } = FULL_CANVAS;
    /* Core cluster, mapped from the core layout into the middle of the ring. */
    for (const id of CORE_IDS) {
      const p = CORE_POS[id];
      const o = OBJECTS[id];
      model.nodes.set(id, {
        id,
        x: cx + (p.x - 710) * 0.92,
        y: cy + (p.y - 440) * 0.88,
        w: 184, h: 48, domain: 'core', label: id,
        sub: `${fmt(o.row_count)} rows · ${Object.keys(o.attributes).length} cols`,
      });
    }
    /* Result files on two interleaved staggered ellipses around the core. */
    const n = RESULT_IDS.length;
    RESULT_IDS.forEach((id, i) => {
      const angle = -Math.PI / 2 + i * 2 * Math.PI / n;
      const ring = i % 2 === 0 ? FULL_RING.outer : FULL_RING.inner;
      let x = cx + ring.rx * Math.cos(angle);
      const y = cy + ring.ry * Math.sin(angle);
      if (i === n - 1) x -= 34; // remove the odd-count seam overlap next to index 0
      model.nodes.set(id, {
        id, x, y, w: 150, h: 38, domain: 'results', label: baseName(id), sub: null,
      });
    });
    /* One bundled edge per ordered pair of files. */
    const pairs = new Map();
    for (const id of OBJ_IDS) {
      for (const fk of OBJECTS[id].foreign_keys) {
        const tgt = fk.references.object;
        if (!OBJECTS[tgt]) continue;
        const key = id + '→' + tgt;
        if (!pairs.has(key)) pairs.set(key, { src: id, tgt, fks: [] });
        pairs.get(key).fks.push(fk);
      }
    }
    for (const [key, g] of pairs) {
      const partial = g.fks.some(f => f.status !== 'verified');
      model.edges.push({
        key, src: g.src, tgt: g.tgt, fks: g.fks,
        status: partial ? 'partial' : 'verified', pairSize: 1, pairIndex: 0,
      });
    }
  }
  model.nodeList = Array.from(model.nodes.values());
  model.edgeByKey = new Map(model.edges.map(e => [e.key, e]));
  return model;
}

/* ------------------------------------------------------------------ geometry */

function rectAnchor(node, tx, ty, pad) {
  const dx = tx - node.x, dy = ty - node.y;
  if (dx === 0 && dy === 0) return { x: node.x, y: node.y };
  const hw = node.w / 2 + pad, hh = node.h / 2 + pad;
  const s = 1 / Math.max(Math.abs(dx) / hw, Math.abs(dy) / hh);
  return { x: node.x + dx * s, y: node.y + dy * s };
}

function edgeGeometry(model, edge) {
  const s = model.nodes.get(edge.src), t = model.nodes.get(edge.tgt);
  const dx = t.x - s.x, dy = t.y - s.y;
  const len = Math.hypot(dx, dy) || 1;
  const bend = edge.pairSize > 1 ? (edge.pairIndex - (edge.pairSize - 1) / 2) * 72 : 0;
  const mx = (s.x + t.x) / 2 + (-dy / len) * bend;
  const my = (s.y + t.y) / 2 + (dx / len) * bend;
  const a = rectAnchor(s, mx, my, 3);
  const b = rectAnchor(t, mx, my, 3);
  return {
    d: `M ${a.x.toFixed(1)} ${a.y.toFixed(1)} Q ${mx.toFixed(1)} ${my.toFixed(1)} ${b.x.toFixed(1)} ${b.y.toFixed(1)}`,
    lx: (a.x + 2 * mx + b.x) / 4,
    ly: (a.y + 2 * my + b.y) / 4,
  };
}

function edgeText(edge, view) {
  if (edge.fks.length === 1) return edge.fks[0].columns.join(' + ');
  if (view === 'core') return edge.fks[0].columns.join(' + ');
  return `${edge.fks.length} links`;
}

function edgeTooltip(edge) {
  return edge.fks.map(fk =>
    `${fk.columns.join(' + ')} → ${fk.references.object}.${fk.references.columns.join(' + ')} ` +
    `[${fk.status}${fk.condition ? '; when ' + fk.condition : ''}]`
  ).join('\n');
}

/* ------------------------------------------------------------------ render */

function renderDiagram() {
  const model = buildModel(state.view);
  state.model = model;
  els.svg.setAttribute('viewBox', `0 0 ${model.width} ${model.height}`);
  els.svg.setAttribute('class', `diagram view-${state.view}`);

  let edgeHtml = '';
  for (const e of model.edges) {
    const g = edgeGeometry(model, e);
    const status = e.status === 'verified' ? 'verified' : 'partial';
    edgeHtml +=
      `<g class="edge ${status}" data-key="${esc(e.key)}" data-src="${esc(e.src)}" data-tgt="${esc(e.tgt)}">` +
        `<title>${esc(edgeTooltip(e))}</title>` +
        `<path class="edge-line" d="${g.d}" marker-end="url(#arrow-${status})"/>` +
        `<path class="edge-hit" d="${g.d}"/>` +
        `<text class="edge-label" x="${g.lx.toFixed(1)}" y="${g.ly.toFixed(1)}">${esc(edgeText(e, state.view))}</text>` +
      `</g>`;
  }

  let nodeHtml = '';
  const ordered = [...model.nodeList].sort((a, b) =>
    (a.domain === 'results' ? 0 : 1) - (b.domain === 'results' ? 0 : 1));
  for (const n of ordered) {
    const o = OBJECTS[n.id];
    const maxChars = n.domain === 'results' ? 19 : 24;
    const label = fitLabel(n.label, maxChars);
    const isCore = n.domain === 'core';
    const titleY = isCore ? n.h * 0.36 : n.h / 2;
    const sub = n.sub ? `<text class="node-sub" x="15" y="${(n.h * 0.71).toFixed(1)}" dominant-baseline="central">${esc(n.sub)}</text>` : '';
    nodeHtml +=
      `<g class="node domain-${n.domain}${o.primary_key ? ' has-pk' : ''}" data-id="${esc(n.id)}" tabindex="0" role="button" ` +
        `aria-label="${esc(n.id)} — ${fmt(o.row_count)} rows, ${Object.keys(o.attributes).length} columns" ` +
        `transform="translate(${(n.x - n.w / 2).toFixed(1)} ${(n.y - n.h / 2).toFixed(1)})">` +
        `<title>${esc(n.id)}</title>` +
        `<rect class="node-card" width="${n.w}" height="${n.h}" rx="${isCore ? 11 : 9}"/>` +
        `<rect class="node-accent" x="0" y="${isCore ? 8 : 6}" width="4" height="${n.h - (isCore ? 16 : 12)}" rx="2" fill="${accentFor(n.id)}"/>` +
        `<text class="node-title" x="15" y="${titleY.toFixed(1)}" dominant-baseline="central">${esc(label)}</text>` +
        sub +
      `</g>`;
  }

  els.viewport.innerHTML = edgeHtml + nodeHtml;
  state.nodeEls = new Map(Array.from(els.viewport.querySelectorAll('.node')).map(el => [el.dataset.id, el]));
  state.edgeEls = Array.from(els.viewport.querySelectorAll('.edge'));

  updateViewButtons();
  applyPartialFilter();
}

function updateViewButtons() {
  const isCore = state.view === 'core';
  els.viewCoreBtn.classList.toggle('active', isCore);
  els.viewAllBtn.classList.toggle('active', !isCore);
  els.countCore.textContent = CORE_IDS.length;
  els.countAll.textContent = OBJ_IDS.length;
  const nEdges = state.model ? state.model.edges.length : 0;
  els.viewCaption.textContent = isCore
    ? `${CORE_IDS.length} core tables · ${nEdges} FK edges drawn`
    : `${OBJ_IDS.length} files · ${nEdges} bundled links (${SCHEMA.summary.fk_entries} FK entries)`;
}

function applyPartialFilter() {
  if (!els.partialToggle) return;
  els.svg.classList.toggle('hide-partial', !els.partialToggle.checked);
}

/* ------------------------------------------------------------------ highlight */

function applyHighlight() {
  const model = state.model;
  if (!model) return;
  const sel = state.selected;
  const hasSel = !!sel && model.nodes.has(sel);
  els.svg.classList.toggle('has-selection', hasSel);

  const neighbors = new Set();
  const incident = new Set();
  if (hasSel) {
    for (const e of model.edges) {
      if (e.src === sel || e.tgt === sel) {
        incident.add(e.key);
        neighbors.add(e.src === sel ? e.tgt : e.src);
      }
    }
  }
  const showLabels = hasSel && incident.size <= 18;

  for (const [id, el] of state.nodeEls) {
    el.classList.toggle('selected', hasSel && id === sel);
    el.classList.toggle('neighbor', hasSel && id !== sel && neighbors.has(id));
    el.classList.toggle('dim', hasSel && id !== sel && !neighbors.has(id));
  }
  for (const el of state.edgeEls) {
    const active = hasSel && incident.has(el.dataset.key);
    el.classList.toggle('active', active);
    el.classList.toggle('dim', hasSel && !active);
    el.classList.toggle('show-label', active && showLabels);
  }
}

function applySearchHits() {
  for (const [id, el] of state.nodeEls) {
    el.classList.toggle('search-hit', state.query !== '' && state.matches.has(id));
  }
}

/* ------------------------------------------------------------------ zoom & pan */

function applyZoom() {
  const z = state.zoom;
  els.viewport.setAttribute('transform', `translate(${z.x.toFixed(2)} ${z.y.toFixed(2)}) scale(${z.k.toFixed(4)})`);
  els.zoomLabel.textContent = `${Math.round(z.k * 100)}%`;
}

function resetZoom() {
  state.zoom = { k: 1, x: 0, y: 0 };
  applyZoom();
}

function setZoomAt(px, py, nextK) {
  const z = state.zoom;
  const k2 = Math.min(5, Math.max(0.55, nextK));
  z.x = px - (px - z.x) * (k2 / z.k);
  z.y = py - (py - z.y) * (k2 / z.k);
  z.k = k2;
  applyZoom();
}

function zoomBy(factor) {
  if (!state.model) return;
  setZoomAt(state.model.width / 2, state.model.height / 2, state.zoom.k * factor);
}

function clientToBase(clientX, clientY) {
  const pt = els.svg.createSVGPoint();
  pt.x = clientX; pt.y = clientY;
  const ctm = els.svg.getScreenCTM();
  if (!ctm) return { x: 0, y: 0 };
  const p = pt.matrixTransform(ctm.inverse());
  return { x: p.x, y: p.y };
}

/* ------------------------------------------------------------------ events */

function bindDiagramEvents() {
  let drag = null;

  els.svg.addEventListener('click', e => {
    const edge = e.target.closest ? e.target.closest('.edge') : null;
    if (edge) {
      const fkIds = state.model.edgeByKey.get(edge.dataset.key).fks.map(f => f.id);
      selectObject(edge.dataset.src, { tab: 'links', fkIds });
      return;
    }
    const node = e.target.closest ? e.target.closest('.node') : null;
    if (node) selectObject(node.dataset.id);
  });

  els.svg.addEventListener('keydown', e => {
    if (e.key !== 'Enter' && e.key !== ' ') return;
    const node = e.target.closest ? e.target.closest('.node') : null;
    if (node) { e.preventDefault(); selectObject(node.dataset.id); }
  });

  els.svg.addEventListener('pointerdown', e => {
    if (!e.target.classList || !e.target.classList.contains('bg')) return;
    drag = { id: e.pointerId, lastX: e.clientX, lastY: e.clientY };
    try { els.svg.setPointerCapture(e.pointerId); } catch (_) {}
    els.canvasWrap.classList.add('dragging');
    if (state.selected) clearSelection();
    e.preventDefault();
  });

  els.svg.addEventListener('pointermove', e => {
    if (!drag || e.pointerId !== drag.id) return;
    const ctm = els.svg.getScreenCTM();
    const scale = ctm ? ctm.a : 1;
    state.zoom.x += (e.clientX - drag.lastX) / scale;
    state.zoom.y += (e.clientY - drag.lastY) / scale;
    drag.lastX = e.clientX; drag.lastY = e.clientY;
    applyZoom();
  });

  const endDrag = e => {
    if (!drag || (e && e.pointerId !== drag.id)) return;
    try { els.svg.releasePointerCapture(drag.id); } catch (_) {}
    drag = null;
    els.canvasWrap.classList.remove('dragging');
  };
  els.svg.addEventListener('pointerup', endDrag);
  els.svg.addEventListener('pointercancel', endDrag);

  els.svg.addEventListener('wheel', e => {
    e.preventDefault();
    const p = clientToBase(e.clientX, e.clientY);
    const factor = Math.exp(-e.deltaY * 0.0013);
    setZoomAt(p.x, p.y, state.zoom.k * factor);
  }, { passive: false });

  els.svg.addEventListener('dblclick', e => {
    if (e.target.classList && e.target.classList.contains('bg')) resetZoom();
  });

  els.zoomIn.addEventListener('click', () => zoomBy(1.25));
  els.zoomOut.addEventListener('click', () => zoomBy(0.8));
  els.zoomFit.addEventListener('click', resetZoom);
  els.partialToggle.addEventListener('change', applyPartialFilter);

  document.querySelectorAll('.seg-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      if (btn.dataset.view !== state.view) setView(btn.dataset.view);
    });
  });
}

/* ------------------------------------------------------------------ view switch */

function setView(view) {
  state.view = view;
  state.zoom = { k: 1, x: 0, y: 0 };
  renderDiagram();
  resetZoom();
  if (state.selected && !state.model.nodes.has(state.selected)) {
    state.selected = null;
    state.fkFocus = null;
    document.body.classList.remove('inspector-open');
    renderInspector();
    updateSidebarSelection();
  }
  applyHighlight();
  applySearchHits();
}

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

