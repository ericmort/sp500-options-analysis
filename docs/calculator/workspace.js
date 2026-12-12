(function () {
  "use strict";
  const M = window.ESWorkspace;
  const $ = id => document.getElementById(id);
  const fmt = new Intl.NumberFormat("en-US", { maximumFractionDigits: 2 });
  const usd = new Intl.NumberFormat("en-US", { style: "currency", currency: "USD", maximumFractionDigits: 2 });
  const compact = new Intl.NumberFormat("en-US", { notation: "compact", maximumFractionDigits: 1 });
  const colors = ["#e6ab68", "#bd99ee", "#65c4ba", "#e887a2", "#c4c96d", "#83a4db"];
  let state = { entry: 7000, iv: 18, days: 0, shift: 0, legs: M.loadPreset("call-spread", 7000) };
  let preset = "call-spread", pinned = 7000, span = 500, geometry = null, pending = false;
  let zoomSpan = span, zoomFrame = null;
  const cash = value => Math.abs(value) < 0.005 ? "$0.00" : `<span class="cash-label">${value < 0 ? "Pay" : "Receive"}</span>${usd.format(Math.abs(value))}`;
  const pnlClass = value => value > 0.005 ? "positive" : value < -0.005 ? "negative" : "";
  const esc = text => String(text).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

  $("preset").innerHTML = Object.entries(M.PRESETS).map(([key, v]) => `<option value="${key}">${v.name}</option>`).join("");
  $("preset").value = preset;
  function custom() { $("construction-title").textContent = "Custom construction"; }
  function renderLegs() {
    $("legs").innerHTML = state.legs.map((l, i) => `<tr data-index="${i}">
      <td><div class="leg-label"><i class="swatch" style="background:${colors[i % colors.length]}"></i><select data-field="type" aria-label="Leg ${i + 1} instrument">${[["call", "Call"], ["put", "Put"], ["future", "ES future"]].map(([type, label]) => `<option value="${type}" ${l.type === type ? "selected" : ""}>${label}</option>`).join("")}</select></div></td>
      <td><input data-field="quantity" type="number" step="1" value="${l.quantity}" required aria-label="Leg ${i + 1} signed quantity"></td>
      <td>${l.type === "future" ? "—" : `<input data-field="strike" type="number" min="0.25" step="0.25" value="${l.strike}" required aria-label="Leg ${i + 1} strike">`}</td>
      <td>${l.type === "future" ? "—" : `<input data-field="dte" type="number" min="0" step="0.25" value="${l.dte}" required aria-label="Leg ${i + 1} entry days to expiry">`}</td>
      <td data-cell="entryPrice"></td><td data-cell="entryCash"></td><td data-cell="exitPrice"></td><td data-cell="exitCash"></td><td data-cell="pnl"></td>
      <td><button class="remove" type="button" data-remove="${i}" aria-label="Remove leg ${i + 1}">×</button></td></tr>`).join("");
  }
  function sync() {
    span = Math.max(50, Math.min(state.entry - 10, span));
    const rangeSelect = $("span");
    const customRange = rangeSelect.querySelector('[data-zoom-range]');
    if (customRange) customRange.remove();
    if (![...rangeSelect.options].some(option => Number(option.value) === span)) {
      const option = document.createElement("option");
      option.value = span;
      option.textContent = `±${fmt.format(span)} points (zoomed)`;
      option.dataset.zoomRange = "1";
      rangeSelect.append(option);
    }
    rangeSelect.value = span;
    const max = M.firstExpiry(state.legs);
    if (Number.isFinite(max) && max >= 0) {
      state.days = Math.min(state.days, max);
      $("days").max = max;
      $("days").value = state.days;
      $("days").disabled = max === 0;
    }
    state.shift = Math.max(1 - state.iv, Math.min(100 - state.iv, state.shift));
    $("iv-shift").min = 1 - state.iv;
    $("iv-shift").max = 100 - state.iv;
    $("iv-shift").value = state.shift;
    $("entry-value").textContent = fmt.format(state.entry);
    $("iv-value").textContent = `${fmt.format(state.iv)}%`;
    $("days-value").textContent = `${fmt.format(state.days)} days`;
    $("shift-value").textContent = `${state.shift > 0 ? "+" : ""}${fmt.format(state.shift)} pts`;
    $("exit-iv").textContent = `Exit IV: ${fmt.format(state.iv + state.shift)}% for every option leg.`;
    $("expiry-hint").textContent = state.legs.some(l => l.type !== "future") ? `First expiry: ${fmt.format(max)} trading days. Later legs retain time value.` : "Futures have no option time decay.";
    $("strike-hint").textContent = $("follow").checked ? "Option strikes move point-for-point with entry." : "Strikes stay fixed when entry changes.";
    pinned = Math.max(state.entry - span, Math.min(state.entry + span, pinned));
  }
  function showComparison(result) {
    $("comparison").hidden = !$("compare").checked;
    if ($("comparison").hidden) return;
    $("comparison-context").textContent = `Assume ES settles at ${fmt.format(pinned)} on each expiry date. Days forward and exit IV apply only to the closing scenario above.`;
    const amount = v => `<td class="${pnlClass(v)}">${usd.format(Math.abs(v) < 0.005 ? 0 : v)}</td>`;
    $("comparison-legs").innerHTML = result.legs.map(l => {
      let action;
      if (l.type === "future") action = "Value future at settlement";
      else if (l.delivered) action = `${l.quantity > 0 ? "Exercise" : "Assigned"} → ${l.delivered > 0 ? "long" : "short"} ${Math.abs(l.delivered)} ES at ${fmt.format(l.strike)}`;
      else action = "Expire worthless";
      return `<tr><th scope="row">${l.quantity > 0 ? "+" : ""}${l.quantity} ${l.type === "future" ? "ES future" : `${fmt.format(l.strike)} ${l.type} · day ${fmt.format(l.dte)}`}</th><td>${action}</td>${amount(l.expiryPnl)}</tr>`;
    }).join("");
    $("comparison-total").innerHTML = `<tr><th colspan="2" scope="row">Combined at ES ${fmt.format(pinned)}</th>${amount(result.expiryPnl)}</tr>`;
  }
  function showPinned() {
    const result = M.evaluate(state, pinned);
    showComparison(result);
    $("legs").querySelectorAll("tr").forEach((tr, i) => {
      const l = result.legs[i];
      for (const key of ["entryPrice", "exitPrice"]) tr.querySelector(`[data-cell="${key}"]`).textContent = fmt.format(l[key]);
      for (const key of ["entryCash", "exitCash"]) tr.querySelector(`[data-cell="${key}"]`).innerHTML = l.type === "future" ? "—" : cash(l[key]);
      const cell = tr.querySelector('[data-cell="pnl"]'); cell.textContent = usd.format(l.pnl); cell.className = pnlClass(l.pnl);
    });
    $("entry-total").innerHTML = cash(result.entryCash);
    $("exit-total").innerHTML = cash(result.exitCash);
    $("pnl-total").textContent = usd.format(result.pnl); $("pnl-total").className = pnlClass(result.pnl);
    $("scenario-label").textContent = `Pinned ES ${fmt.format(pinned)}`;
    $("scenario-pnl").textContent = usd.format(result.pnl); $("scenario-pnl").className = pnlClass(result.pnl);
    $("chart-context").textContent = `Entry ES ${fmt.format(state.entry)} · ${fmt.format(state.days)} trading days forward · IV ${fmt.format(state.iv)}% → ${fmt.format(state.iv + state.shift)}% · table at pinned price`;
    $("chart").setAttribute("aria-valuenow", pinned);
    $("chart").setAttribute("aria-valuetext", `ES ${fmt.format(pinned)}, net P&L ${usd.format(result.pnl)}`);
  }
  function draw() {
    const box = $("chart"), W = Math.max(280, box.clientWidth), H = Math.max(240, box.clientHeight);
    const L = 78, R = 22, T = 22, B = 40;
    const lo = state.entry - span, hi = state.entry + span;
    const xs = [...new Set([lo, hi, state.entry, pinned, ...state.legs.filter(l => l.type !== "future").map(l => l.strike), ...Array.from({ length: 201 }, (_, i) => lo + (hi - lo) * i / 200)])].filter(x => x >= lo && x <= hi).sort((a, b) => a - b);
    const results = xs.map(x => M.evaluate(state, x));
    const showLegs = $("show-legs").checked;
    const values = results.flatMap(r => [r.pnl, ...(showLegs ? r.legs.map(l => l.pnl) : [])]);
    let min = Math.min(0, ...values), max = Math.max(0, ...values);
    const pad = Math.max(50, (max - min) * 0.08); min -= pad; max += pad;
    const sx = x => L + (x - lo) / (hi - lo) * (W - L - R);
    const sy = y => T + (max - y) / (max - min) * (H - T - B);
    geometry = { W, L, R, lo, hi };
    const path = vals => vals.map((v, i) => `${i ? "L" : "M"}${sx(xs[i]).toFixed(2)},${sy(v).toFixed(2)}`).join("");
    let svg = '<title>Net construction profit and loss, with individual leg contributions</title>';
    for (let i = 0; i <= 5; i++) {
      const y = min + (max - min) * i / 5;
      svg += `<line class="grid-line" x1="${L}" x2="${W - R}" y1="${sy(y)}" y2="${sy(y)}"/><text x="${L - 9}" y="${sy(y) + 4}" text-anchor="end">${esc(compact.format(y))}</text>`;
    }
    const count = Math.max(2, Math.floor((W - L - R) / 110));
    for (let i = 0; i <= count; i++) {
      const x = lo + (hi - lo) * i / count;
      svg += `<line class="grid-line" x1="${sx(x)}" x2="${sx(x)}" y1="${T}" y2="${H - B}"/><text x="${sx(x)}" y="${H - B + 20}" text-anchor="middle">${fmt.format(x)}</text>`;
    }
    svg += `<line class="zero-line" x1="${L}" x2="${W - R}" y1="${sy(0)}" y2="${sy(0)}"/><line class="entry-line" x1="${sx(state.entry)}" x2="${sx(state.entry)}" y1="${T}" y2="${H - B}"/><text x="${sx(state.entry) + 5}" y="14">Entry ${fmt.format(state.entry)}</text>`;
    if (showLegs) state.legs.forEach((_, i) => { svg += `<path d="${path(results.map(r => r.legs[i].pnl))}" fill="none" stroke="${colors[i % colors.length]}" stroke-width="1.5" opacity=".8"/>`; });
    svg += `<path d="${path(results.map(r => r.pnl))}" fill="none" stroke="#67b3ff" stroke-width="3.5"/>`;
    const net = M.evaluate(state, pinned).pnl;
    svg += `<line class="pin-line" x1="${sx(pinned)}" x2="${sx(pinned)}" y1="${T}" y2="${H - B}"/><circle cx="${sx(pinned)}" cy="${sy(net)}" r="5" fill="#67b3ff" stroke="#0b1018" stroke-width="2"/>`;
    svg += `<text x="${(L + W - R) / 2}" y="${H - 2}" text-anchor="middle">ES price at scenario exit</text><text transform="translate(14 ${(T + H - B) / 2}) rotate(-90)" text-anchor="middle">P&amp;L ($)</text>`;
    $("plot").setAttribute("viewBox", `0 0 ${W} ${H}`); $("plot").innerHTML = svg;
    box.setAttribute("aria-valuemin", lo); box.setAttribute("aria-valuemax", hi);
    $("legend").innerHTML = '<span class="net"><i style="background:#67b3ff"></i>Net P&amp;L</span>' + (showLegs ? state.legs.map((l, i) => `<span><i style="background:${colors[i % colors.length]}"></i>${l.quantity > 0 ? "+" : ""}${l.quantity} ${l.type === "future" ? "ES future" : `${fmt.format(l.strike)} ${l.type} · ${fmt.format(l.dte)} DTE`}</span>`).join("") : "");
  }
  function update() {
    try {
      sync(); M.validate(state);
      const invalid = $("legs").querySelector("input:invalid");
      if (invalid) throw new Error("Complete the leg inputs using valid increments.");
      $("error").hidden = true; $("chart").removeAttribute("aria-disabled");
      showPinned(); draw(); $("chart-tip").hidden = true;
    } catch (e) {
      $("error").textContent = e.message; $("error").hidden = false;
      $("comparison").hidden = true;
      geometry = null; $("plot").innerHTML = ""; $("legend").textContent = ""; $("chart-tip").hidden = true;
      $("chart").setAttribute("aria-disabled", "true");
      $("legs").querySelectorAll("[data-cell]").forEach(cell => { cell.textContent = "—"; });
      ["entry-total", "exit-total", "pnl-total", "scenario-pnl"].forEach(id => { $(id).textContent = "—"; });
    }
  }
  function load() {
    preset = $("preset").value; state.legs = M.loadPreset(preset, state.entry);
    $("construction-title").textContent = M.PRESETS[preset].name;
    renderLegs(); update();
  }
  $("preset").addEventListener("change", load); $("reload").addEventListener("click", load);
  $("entry").addEventListener("input", e => {
    state = M.rebase(state, Number(e.target.value), $("follow").checked); renderLegs(); update();
  });
  for (const [id, field] of [["iv", "iv"], ["days", "days"], ["iv-shift", "shift"]]) $(id).addEventListener("input", e => { state[field] = Number(e.target.value); update(); });
  $("follow").addEventListener("change", update);
  $("show-legs").addEventListener("change", update);
  $("compare").addEventListener("change", update);
  $("span").addEventListener("change", e => {
    if (zoomFrame !== null) cancelAnimationFrame(zoomFrame);
    zoomFrame = null;
    span = Number(e.target.value); zoomSpan = span; update();
  });
  $("reset-price").addEventListener("click", () => { pinned = state.entry; update(); });
  $("add-option").addEventListener("click", () => { state.legs.push({ type: "call", quantity: 1, strike: state.entry, dte: 21 }); custom(); renderLegs(); update(); });
  $("add-future").addEventListener("click", () => { state.legs.push({ type: "future", quantity: 1, strike: state.entry, dte: 0 }); custom(); renderLegs(); update(); });
  $("legs").addEventListener("change", e => {
    const field = e.target.dataset.field, tr = e.target.closest("tr");
    if (!field || !tr) return;
    const leg = state.legs[Number(tr.dataset.index)];
    if (field === "type") {
      const wasFuture = leg.type === "future"; leg.type = e.target.value;
      if (wasFuture && leg.type !== "future") { leg.strike = state.entry; leg.dte = 21; }
      renderLegs();
    } else leg[field] = e.target.value === "" ? NaN : Number(e.target.value);
    custom(); update();
  });
  $("legs").addEventListener("click", e => {
    const button = e.target.closest("[data-remove]"); if (!button) return;
    state.legs.splice(Number(button.dataset.remove), 1); custom(); renderLegs(); update();
  });
  function eventPrice(e) {
    if (!geometry) return null;
    const { W, L, R, lo, hi } = geometry, rect = $("plot").getBoundingClientRect();
    if (!rect.width) return null;
    const x = (e.clientX - rect.left) / rect.width * W;
    return Math.max(lo, Math.min(hi, Math.round((lo + (x - L) / (W - L - R) * (hi - lo)) / 10) * 10));
  }
  $("chart").addEventListener("pointermove", e => {
    const price = eventPrice(e); if (price === null) return;
    const r = M.evaluate(state, price);
    $("chart-tip").textContent = `ES ${fmt.format(price)} · Net ${usd.format(r.pnl)} · Click to pin this scenario`;
    $("chart-tip").hidden = false;
  });
  $("chart").addEventListener("pointerleave", () => { $("chart-tip").hidden = true; });
  $("chart").addEventListener("click", e => { const price = eventPrice(e); if (price !== null) { pinned = price; update(); } });
  $("chart").addEventListener("wheel", e => {
    // Keep browser pinch-zoom and horizontal scrolling available.
    if (!geometry || e.ctrlKey || e.metaKey || !e.deltaY || Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;
    e.preventDefault();
    if (zoomFrame === null && Math.round(zoomSpan / 10) * 10 !== span) zoomSpan = span;
    const unit = e.deltaMode === 1 ? 16 : e.deltaMode === 2 ? $("chart").clientHeight : 1;
    const delta = Math.max(-200, Math.min(200, e.deltaY * unit));
    zoomSpan = Math.max(50, Math.min(state.entry - 10, zoomSpan * Math.exp(-delta * 0.003)));
    if (zoomFrame !== null) return;
    zoomFrame = requestAnimationFrame(() => {
      zoomFrame = null;
      span = Math.round(zoomSpan / 10) * 10;
      update();
    });
  }, { passive: false });
  $("chart").addEventListener("keydown", e => {
    if (!geometry || !["ArrowLeft", "ArrowRight", "Home", "End"].includes(e.key)) return;
    e.preventDefault();
    pinned = e.key === "Home" ? geometry.lo : e.key === "End" ? geometry.hi : pinned + (e.key === "ArrowRight" ? 1 : -1) * (e.shiftKey ? 100 : 10);
    update();
  });
  $("help-open").addEventListener("click", () => $("help").showModal());
  $("help-close").addEventListener("click", () => $("help").close());
  const resize = new ResizeObserver(() => {
    if (pending) return; pending = true;
    requestAnimationFrame(() => { pending = false; if (geometry) draw(); });
  });
  resize.observe($("chart"));
  renderLegs(); update();
})();
