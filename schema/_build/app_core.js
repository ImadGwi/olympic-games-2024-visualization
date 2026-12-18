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
    /* Result files on two interleaved staggered ellipses around the core.
       The phase puts the unavoidable outer/outer seam at the right-hand tip,
       where the ring's vertical spacing is largest, so no cards collide. */
    const n = RESULT_IDS.length;
    RESULT_IDS.forEach((id, i) => {
      const angle = Math.PI / n + i * 2 * Math.PI / n;
      const ring = i % 2 === 0 ? FULL_RING.outer : FULL_RING.inner;
      const x = cx + ring.rx * Math.cos(angle);
      const y = cy + ring.ry * Math.sin(angle);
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
    const maxChars = n.domain === 'results' ? 21 : 27;
    const label = fitLabel(n.label, maxChars);
    const isCore = n.domain === 'core';
    const titleY = isCore ? n.h * 0.36 : n.h / 2;
    /* Long labels are gently condensed to the card's inner width instead of truncated. */
    const squeeze = isCore ? label.length >= 24 : label.length >= 19;
    const lenAttr = squeeze ? ` textLength="${n.w - 30}" lengthAdjust="spacingAndGlyphs"` : '';
    const sub = n.sub ? `<text class="node-sub" x="15" y="${(n.h * 0.71).toFixed(1)}" dominant-baseline="central">${esc(n.sub)}</text>` : '';
    nodeHtml +=
      `<g class="node domain-${n.domain}${o.primary_key ? ' has-pk' : ''}" data-id="${esc(n.id)}" tabindex="0" role="button" ` +
        `aria-label="${esc(n.id)} — ${fmt(o.row_count)} rows, ${Object.keys(o.attributes).length} columns" ` +
        `transform="translate(${(n.x - n.w / 2).toFixed(1)} ${(n.y - n.h / 2).toFixed(1)})">` +
        `<title>${esc(n.id)}</title>` +
        `<rect class="node-card" width="${n.w}" height="${n.h}" rx="${isCore ? 11 : 9}"/>` +
        `<rect class="node-accent" x="0" y="${isCore ? 8 : 6}" width="4" height="${n.h - (isCore ? 16 : 12)}" rx="2" fill="${accentFor(n.id)}"/>` +
        `<text class="node-title" x="15" y="${titleY.toFixed(1)}" dominant-baseline="central"${lenAttr}>${esc(label)}</text>` +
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
