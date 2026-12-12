/* Standalone European futures-option model, independent of the wiki widgets. */
(function () {
  "use strict";
  const MULTIPLIER = 50;
  const PRESETS = {
    "long-call": { name: "Long call", legs: [["call", 1, 0, 21]] },
    "long-put": { name: "Long put", legs: [["put", 1, 0, 21]] },
    straddle: { name: "Long straddle", legs: [["call", 1, 0, 21], ["put", 1, 0, 21]] },
    strangle: { name: "Long strangle", legs: [["call", 1, 100, 21], ["put", 1, -100, 21]] },
    "put-spread": { name: "Bear put spread", legs: [["put", 1, 0, 21], ["put", -1, -100, 21]] },
    "call-spread": { name: "Bull call spread", legs: [["call", 1, 0, 21], ["call", -1, 100, 21]] },
    "iron-condor": { name: "Short iron condor", legs: [["put", -1, -100, 21], ["put", 1, -150, 21], ["call", -1, 100, 21], ["call", 1, 150, 21]] },
    butterfly: { name: "Long call butterfly", legs: [["call", 1, -50, 21], ["call", -2, 0, 21], ["call", 1, 50, 21]] },
    collar: { name: "Collar on long ES", legs: [["future", 1, 0, 0], ["put", 1, -300, 21], ["call", -1, 150, 21]] },
    "protective-put": { name: "Protective put on long ES", legs: [["future", 1, 0, 0], ["put", 1, -100, 21]] },
    "covered-call": { name: "Covered call on long ES", legs: [["future", 1, 0, 0], ["call", -1, 100, 21]] },
    "put-spread-collar": { name: "Put-spread collar on long ES", legs: [["future", 1, 0, 0], ["put", 1, -200, 30], ["put", -1, -400, 30], ["call", -1, 150, 30]] },
    "ratio-put": { name: "1×2 put ratio spread", legs: [["put", 1, -100, 30], ["put", -2, -250, 30]] },
    calendar: { name: "Put calendar spread", legs: [["put", -1, 0, 7], ["put", 1, 0, 35]] },
    "short-put": { name: "Naked short put", legs: [["put", -1, -150, 21]] },
  };
  function cdf(x) {
    const z = Math.abs(x) / Math.SQRT2, t = 1 / (1 + 0.3275911 * z);
    const erf = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-z * z);
    return 0.5 * (1 + (x < 0 ? -erf : erf));
  }
  function price(type, future, strike, days, iv) {
    if (type === "future") return future;
    const sign = type === "call" ? 1 : -1;
    if (days === 0) return Math.max(sign * (future - strike), 0);
    const t = days / 252, vol = iv / 100;
    const d1 = (Math.log(future / strike) + 0.5 * vol * vol * t) / (vol * Math.sqrt(t));
    const d2 = d1 - vol * Math.sqrt(t);
    return Math.max(0, Math.exp(-0.045 * t) * sign * (future * cdf(sign * d1) - strike * cdf(sign * d2)));
  }
  const firstExpiry = legs => {
    const options = legs.filter(l => l.type !== "future");
    return options.length ? Math.min(...options.map(l => l.dte)) : 0;
  };
  function validate(state) {
    const { entry, iv, days, shift, legs } = state;
    if (![entry, iv, days, shift].every(Number.isFinite) || entry <= 0 || iv <= 0 || iv + shift <= 0) throw new Error("Entry price and both IVs must be positive finite values.");
    for (const l of legs) {
      if (!["call", "put", "future"].includes(l.type) || !Number.isInteger(l.quantity) || l.quantity === 0) throw new Error("Each leg needs a nonzero whole quantity: positive for long, negative for short.");
      if (l.type !== "future" && (!Number.isFinite(l.strike) || l.strike <= 0 || !Number.isFinite(l.dte) || l.dte < 0)) throw new Error("Option strikes must be positive and entry DTE cannot be negative.");
    }
    if (days < 0 || days > firstExpiry(legs)) throw new Error("Days forward cannot exceed the first option expiry.");
  }
  function evaluate(state, scenario) {
    validate(state);
    if (!Number.isFinite(scenario) || scenario <= 0) throw new Error("Scenario ES price must be positive.");
    const legs = state.legs.map(l => {
      const entryPrice = price(l.type, state.entry, l.strike, l.dte, state.iv);
      const exitPrice = price(l.type, scenario, l.strike, l.type === "future" ? 0 : l.dte - state.days, state.iv + state.shift);
      const entryCash = l.type === "future" ? 0 : -entryPrice * l.quantity * MULTIPLIER;
      const exitCash = l.type === "future" ? 0 : exitPrice * l.quantity * MULTIPLIER;
      const pnl = (exitPrice - entryPrice) * l.quantity * MULTIPLIER;
      const direction = l.type === "call" ? 1 : -1;
      const delivered = l.type !== "future" && direction * (scenario - l.strike) > 0 ? direction * l.quantity : 0;
      const expiryPnl = l.type === "future" ? pnl : entryCash + delivered * (scenario - l.strike) * MULTIPLIER;
      return { ...l, entryPrice, exitPrice, entryCash, exitCash, pnl, delivered, expiryPnl };
    });
    return { legs, entryCash: legs.reduce((a, l) => a + l.entryCash, 0), exitCash: legs.reduce((a, l) => a + l.exitCash, 0), pnl: legs.reduce((a, l) => a + l.pnl, 0), expiryPnl: legs.reduce((a, l) => a + l.expiryPnl, 0) };
  }
  function loadPreset(key, entry) {
    if (!Object.hasOwn(PRESETS, key)) throw new Error("Unknown strategy preset.");
    return PRESETS[key].legs.map(([type, quantity, offset, dte]) => ({ type, quantity, strike: entry + offset, dte }));
  }
  function rebase(state, entry, follow) {
    const delta = entry - state.entry;
    return { ...state, entry, legs: state.legs.map(l => ({ ...l, strike: l.type === "future" ? entry : l.strike + (follow ? delta : 0) })) };
  }
  const api = { PRESETS, MULTIPLIER, price, evaluate, validate, loadPreset, rebase, firstExpiry };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else window.ESWorkspace = api;
})();
