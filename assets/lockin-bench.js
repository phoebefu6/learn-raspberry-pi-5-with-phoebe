/* learn-raspberry-pi-5-with-phoebe - the Lock-in Meter bench (builder session 7)
   Pure computation in the browser. Every number on the page is printed by compute() below.
   The weights are a teaching model, not a standard. */
(function (root) {
  "use strict";

  var FORMAT = { "markdown": 1.0, "csv/json": 0.7, "html/pdf": 0.3, "none": 0 };
  var STORAGE = { "own-cpu-plain": 1.0, "cloud-plain-export": 0.63, "cloud-proprietary": 0.29, "cloud-no-export": 0 };
  var SETUP_MIN = { "own-cpu-plain": 0, "cloud-plain-export": 20, "cloud-proprietary": 60, "cloud-no-export": 240 };
  var SEC_PER_ITEM = { "markdown": 0, "csv/json": 0.5, "html/pdf": 3, "none": 30 };
  var WEIGHTS = {
    balanced: { format: 40, storage: 35, role: 25 },
    "format-heavy": { format: 60, storage: 25, role: 15 },
    "storage-heavy": { format: 25, storage: 60, role: 15 }
  };

  function roleScore(t) {
    if (t.role === "home") return t.storage === "own-cpu-plain" ? 1 : 0;
    if (t.role === "source") return t.onlyCopy ? 0.6 : 1;
    return 1; /* pipe, viewer, worker */
  }

  function portability(t, w) {
    return Math.round(w.format * FORMAT[t.format] + w.storage * STORAGE[t.storage] + w.role * roleScore(t));
  }

  /* Leaving a tool costs its setup (or the pipe swap) plus, only when it holds the only copy,
     the time to get every item back out. A rehearsed exit costs a quarter. */
  function exitMinutes(t) {
    var setup = t.swapMin != null ? t.swapMin : SETUP_MIN[t.storage];
    var m = t.onlyCopy ? setup + (t.items * SEC_PER_ITEM[t.format]) / 60 : setup / 2;
    if (t.swapMin != null) m = setup;
    if (t.rehearsed) m = m / 4;
    return Math.round(m);
  }

  function compute(tools, opts) {
    opts = opts || {};
    var w = WEIGHTS[opts.weights || "balanced"];
    var rows = tools.map(function (t) {
      return {
        name: t.name, role: t.role, items: t.items, price: t.price,
        portability: portability(t, w), exitMin: exitMinutes(t),
        lostIfGone: t.onlyCopy ? t.items : 0
      };
    });
    var itemSum = rows.reduce(function (s, r) { return s + r.items; }, 0) || 1;
    var stack = Math.round(rows.reduce(function (s, r) { return s + r.portability * r.items; }, 0) / itemSum);
    var exitTotal = rows.reduce(function (s, r) { return s + r.exitMin; }, 0);
    var bill = rows.reduce(function (s, r) { return s + r.price; }, 0);
    var out = { rows: rows, stack: stack, exitHours: Math.round(exitTotal / 6) / 10, bill: bill };

    if (opts.doubles != null && rows[opts.doubles]) {
      var d = rows[opts.doubles];
      out.doubled = {
        name: d.name, billAfter: bill + d.price,
        trapped: d.role === "home" && tools[opts.doubles].storage !== "own-cpu-plain",
        exitMin: d.exitMin
      };
    }
    if (opts.gone != null && rows[opts.gone]) {
      var g = rows[opts.gone];
      out.gone = { name: g.name, lost: g.lostIfGone,
        share: Math.round(1000 * g.lostIfGone / itemSum) / 10 };
    }
    return out;
  }

  /* Four stacks of the same seven places (constructed; your numbers will differ).
     items = things that hold your thinking, not every file on disk. */
  function base() {
    return [
      { name: "Company Claude", role: "source", storage: "cloud-no-export", format: "none", items: 600, price: 0, onlyCopy: true },
      { name: "Personal Claude", role: "source", storage: "cloud-plain-export", format: "csv/json", items: 400, price: 20, onlyCopy: true },
      { name: "Personal ChatGPT", role: "source", storage: "cloud-plain-export", format: "csv/json", items: 800, price: 20, onlyCopy: true },
      { name: "Obsidian (+ Sync)", role: "viewer", storage: "own-cpu-plain", format: "markdown", items: 900, price: 8, onlyCopy: false, swapMin: 180 },
      { name: "Notion", role: "home", storage: "cloud-proprietary", format: "csv/json", items: 1200, price: 10, onlyCopy: true },
      { name: "Google shared drive", role: "source", storage: "cloud-plain-export", format: "html/pdf", items: 3000, price: 2, onlyCopy: true },
      { name: "3 laptops", role: "source", storage: "own-cpu-plain", format: "html/pdf", items: 2000, price: 0, onlyCopy: true }
    ];
  }

  function rung(n) {
    var t = base();
    if (n >= 2) { /* monthly exports land on a laptop */
      [1, 2, 4].forEach(function (i) { t[i].onlyCopy = false; });
    }
    if (n >= 3) { /* plain files on your own CPU are home; every app becomes a pipe, viewer, worker or source */
      t[4].role = "source";
      t[0].role = "worker"; t[1].role = "worker"; t[2].role = "worker";
      t[0].onlyCopy = false; t[5].onlyCopy = false; t[6].onlyCopy = false;
      t[3].role = "pipe";
      t.push({ name: "Pi vault (home)", role: "home", storage: "own-cpu-plain", format: "markdown", items: 3000, price: 0, onlyCopy: false });
    }
    if (n >= 4) { /* nightly git history + a rehearsed pipe swap */
      t[3].rehearsed = true;
      t.push({ name: "Private git history", role: "pipe", storage: "cloud-plain-export", format: "markdown", items: 3000, price: 0, onlyCopy: false, rehearsed: true });
    }
    return t;
  }

  var RUNGS = [
    { id: 1, label: "1 · Everything lives in apps" },
    { id: 2, label: "2 · Apps + monthly exports" },
    { id: 3, label: "3 · Files on your CPU, apps as pipes" },
    { id: 4, label: "4 · + git history, rehearsed swap" }
  ];

  var api = { compute: compute, rung: rung, RUNGS: RUNGS, WEIGHTS: WEIGHTS, portability: portability, exitMinutes: exitMinutes };

  /* ---------- DOM ---------- */
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }

  function mount(host) {
    var state = { rung: 1, tools: rung(1), weights: "balanced", doubles: 4, gone: 4 };

    var bar = el("div", "lb-bar");
    var rungBtns = RUNGS.map(function (r) {
      var b = el("button", "lb-rung", r.label); b.type = "button";
      b.addEventListener("click", function () { setRung(r.id); });
      bar.appendChild(b); return b;
    });
    host.appendChild(bar);

    var ctl = el("div", "lb-ctl");
    var wSel = el("select", "lb-sel"); wSel.id = "lb-weights";
    Object.keys(WEIGHTS).forEach(function (k) { var o = el("option", null, "weights: " + k); o.value = k; wSel.appendChild(o); });
    var dSel = el("select", "lb-sel"); dSel.id = "lb-doubles";
    var gSel = el("select", "lb-sel"); gSel.id = "lb-gone";
    ctl.appendChild(wSel); ctl.appendChild(el("span", "lb-lab", "price doubles:")); ctl.appendChild(dSel);
    ctl.appendChild(el("span", "lb-lab", "tool disappears:")); ctl.appendChild(gSel);
    host.appendChild(ctl);

    var tiles = el("div", "lb-tiles"); host.appendChild(tiles);
    var tWrap = el("div", "lb-scroll"); var table = el("table", "clean lb-table"); tWrap.appendChild(table); host.appendChild(tWrap);
    var addB = el("button", "lb-rung", "+ add a tool"); addB.type = "button"; host.appendChild(addB);
    addB.addEventListener("click", function () { state.tools.push({ name: "new tool", role: "source", storage: "cloud-plain-export", format: "markdown", items: 100, price: 0, onlyCopy: true }); fillSel(dSel, state.doubles); fillSel(gSel, state.gone); render(); });
    var verdict = el("p", "lb-verdict"); host.appendChild(verdict);
    host.appendChild(el("p", "lb-note", "The weights are a teaching model, not a standard; change them and watch the ranking. Item counts are constructed; your numbers will differ."));

    wSel.addEventListener("change", function () { state.weights = wSel.value; render(); });
    dSel.addEventListener("change", function () { state.doubles = +dSel.value; render(); });
    gSel.addEventListener("change", function () { state.gone = +gSel.value; render(); });

    function fillSel(sel, cur) {
      sel.innerHTML = "";
      state.tools.forEach(function (t, i) { var o = el("option", null, t.name); o.value = i; if (i === cur) o.selected = true; sel.appendChild(o); });
    }

    function tile(label, value, sub) {
      var t = el("div", "lb-tile"); t.appendChild(el("span", "lb-tl", label)); t.appendChild(el("b", "lb-tv", value)); if (sub) t.appendChild(el("span", "lb-ts", sub)); return t;
    }

    function cellSelect(tool, key, opts) {
      var td = el("td"); var s = el("select", "lb-sel"); s.setAttribute("aria-label", key + ": " + tool.name);
      opts.forEach(function (o) { var op = el("option", null, o); op.value = o; if (tool[key] === o) op.selected = true; s.appendChild(op); });
      s.addEventListener("change", function () { tool[key] = s.value; delete tool.swapMin; render(); });
      td.appendChild(s); return td;
    }
    function cellInput(tool, key, type) {
      var td = el("td"); var inp = el("input", "lb-in lb-in-" + type); inp.type = type; inp.value = tool[key]; inp.setAttribute("aria-label", key + ": " + tool.name);
      if (type === "number") inp.min = "0";
      inp.addEventListener("change", function () {
        tool[key] = type === "number" ? Math.max(0, +inp.value || 0) : inp.value;
        if (key === "name") { fillSel(dSel, state.doubles); fillSel(gSel, state.gone); }
        render();
      });
      td.appendChild(inp); return td;
    }

    function render() {
      var r = compute(state.tools, { weights: state.weights, doubles: state.doubles, gone: state.gone });
      rungBtns.forEach(function (b, i) { b.classList.toggle("on", i + 1 === state.rung); });
      tiles.innerHTML = "";
      tiles.appendChild(tile("stack portability", r.stack + " / 100", "items-weighted"));
      tiles.appendChild(tile("time to leave every tool", r.exitHours + " h", "sum of exit minutes"));
      tiles.appendChild(tile("lost if " + r.gone.name + " disappears", String(r.gone.lost), r.gone.share + "% of items"));
      tiles.appendChild(tile("bill if " + r.doubled.name + " doubles", "USD " + r.doubled.billAfter, "from USD " + r.bill + " a month"));

      table.innerHTML = "";
      var hd = el("tr"); ["tool", "role", "storage", "format", "items", "USD / month", "only copy", "portability", "exit min"].forEach(function (h) { hd.appendChild(el("th", null, h)); });
      table.appendChild(hd);
      r.rows.forEach(function (row, i) {
        var tool = state.tools[i];
        var tr = el("tr");
        tr.appendChild(cellInput(tool, "name", "text"));
        tr.appendChild(cellSelect(tool, "role", ["home", "pipe", "viewer", "worker", "source"]));
        tr.appendChild(cellSelect(tool, "storage", Object.keys(STORAGE)));
        tr.appendChild(cellSelect(tool, "format", Object.keys(FORMAT)));
        tr.appendChild(cellInput(tool, "items", "number"));
        tr.appendChild(cellInput(tool, "price", "number"));
        var oc = el("td"); var cb = el("input"); cb.type = "checkbox"; cb.checked = !!tool.onlyCopy; cb.setAttribute("aria-label", "only copy: " + tool.name);
        cb.addEventListener("change", function () { tool.onlyCopy = cb.checked; render(); }); oc.appendChild(cb); tr.appendChild(oc);
        var pc = el("td"); var meter = el("span", "lb-meter"); var fill = el("span", "lb-fill"); fill.style.width = row.portability + "%"; meter.appendChild(fill); pc.appendChild(meter); pc.appendChild(el("span", "lb-num", " " + row.portability)); tr.appendChild(pc);
        tr.appendChild(el("td", "lb-num", String(row.exitMin)));
        if (i === state.gone) tr.className = "lb-hl";
        table.appendChild(tr);
      });

      var v;
      if (r.doubled.trapped) v = r.doubled.name + " is acting as home and is not on your own machine. If its price doubles you pay it, or spend about " + r.doubled.exitMin + " minutes leaving, and " + r.gone.lost + " items go with it if it disappears.";
      else if (r.gone.lost > 0) v = "No tool is a trapped home, but " + r.gone.name + " still holds the only copy of " + r.gone.lost + " items. Export or distil them into the vault.";
      else v = "No tool holds the only copy of anything you selected, and no home sits in someone else's cloud. If " + r.doubled.name + " doubles in price, drop it: about " + r.doubled.exitMin + " minutes.";
      verdict.textContent = v;
      host.setAttribute("data-stack", r.stack);
      host.setAttribute("data-exit-hours", r.exitHours);
    }

    function setRung(n) {
      state.rung = n; state.tools = rung(n);
      if (state.doubles >= state.tools.length) state.doubles = 4;
      if (state.gone >= state.tools.length) state.gone = 4;
      fillSel(dSel, state.doubles); fillSel(gSel, state.gone);
      render();
    }

    setRung(1);
    api.setRung = setRung;
    api.state = state;
  }

  root.LOCKIN_BENCH = api;
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  if (typeof document !== "undefined") {
    var go = function () { var h = document.getElementById("lockin-bench"); if (h) mount(h); };
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
  }
})(typeof window !== "undefined" ? window : this);
