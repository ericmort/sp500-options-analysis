// Run with: node scripts/test_workspace.cjs
const assert = require('node:assert/strict');
const { test } = require('node:test');
const M = require('../docs/calculator/model.js');
const near = (a, b, tol = 1e-7) => assert(Math.abs(a - b) < tol, `${a} != ${b}`);
const state = key => ({ entry: 7000, iv: 18, days: 0, shift: 0, legs: M.loadPreset(key, 7000) });

test('All 15 presets open at zero P&L and sum individual legs at later scenarios', () => {
  assert.equal(Object.keys(M.PRESETS).length, 15);
  for (const key of Object.keys(M.PRESETS)) {
    const s = state(key);
    near(M.evaluate(s, s.entry).pnl, 0);
    s.days = M.firstExpiry(s.legs) / 2;
    s.shift = 4;
    for (const exit of [6500, 7000, 7500]) {
      const r = M.evaluate(s, exit);
      near(r.pnl, r.legs.reduce((sum, l) => sum + l.pnl, 0));
      near(r.pnl, r.entryCash + r.exitCash + r.legs.filter(l => l.type === 'future').reduce((sum, l) => sum + l.pnl, 0));
    }
  }
});

test('Black-76 satisfies put-call parity and matches a known put quote', () => {
  near(M.price('call', 7000, 7100, 21, 18) - M.price('put', 7000, 7100, 21, 18), Math.exp(-0.045 * 21 / 252) * (7000 - 7100));
  near(M.price('put', 7330, 7230, 21, 18), 105.738511, 0.001);
  near(M.price('put', 7000, 7100, 0, 18), 100);
  near(M.price('call', 7000, 7100, 0, 18), 0);
});

test('Exercise and assignment deliver opposite ES positions and preserve entry premium', () => {
  for (const [type, exit, direction] of [['call', 7100, 1], ['put', 6900, -1]]) {
    for (const quantity of [-2, 2]) {
      const s = state(`long-${type}`);
      s.legs[0].quantity = quantity;
      const r = M.evaluate(s, exit);
      assert.equal(r.legs[0].delivered, quantity * direction);
      near(r.expiryPnl, r.entryCash + quantity * 5000);
      assert(Math.abs(r.expiryPnl - r.pnl) > 1);
      for (const price of [7000, 14000 - exit]) {
        const unexercised = M.evaluate(s, price);
        assert.equal(unexercised.legs[0].delivered, 0);
        near(unexercised.expiryPnl, unexercised.entryCash);
        assert(Math.abs(unexercised.expiryPnl - unexercised.pnl) > 1);
      }
    }
  }
});

test('Protective put offsets the existing future; all co-expiring preset exits agree at expiry', () => {
  const protectedTrade = M.evaluate(state('protective-put'), 6500);
  near(protectedTrade.expiryPnl, protectedTrade.entryCash - 100 * 50);
  for (const key of Object.keys(M.PRESETS)) {
    const s = state(key);
    s.days = M.firstExpiry(s.legs);
    for (const price of [6500, 7000, 7500]) {
      const r = M.evaluate(s, price);
      for (const l of r.legs.filter(l => l.type === 'future' || l.dte === s.days)) near(l.expiryPnl, l.pnl);
      if (key !== 'calendar') near(r.expiryPnl, r.pnl);
      else near(r.expiryPnl, r.entryCash); // Opposite puts at the same strike and settlement price.
      near(M.evaluate({ ...s, days: 0, shift: 12 }, price).expiryPnl, r.expiryPnl);
    }
  }
});

test('Long debit spread expiry bounds, breakeven, and entry/exit cash signs', () => {
  const s = state('call-spread');
  const entry = M.evaluate(s, 7000);
  assert(entry.legs[0].entryCash < 0);
  assert(entry.legs[1].entryCash > 0);
  const debit = -entry.entryCash;
  s.days = 21;
  near(M.evaluate(s, 6500).pnl, -debit);
  near(M.evaluate(s, 7500).pnl, 100 * 50 - debit);
  near(M.evaluate(s, 7000 + debit / 50).pnl, 0);
});

test('Calendar first-expiry value retains the later option time value', () => {
  const s = state('calendar');
  assert.equal(M.firstExpiry(s.legs), 7);
  s.days = 7;
  const r = M.evaluate(s, 7000);
  near(r.legs[0].exitPrice, 0);
  assert(r.legs[1].exitPrice > 0);
  near(r.legs[1].exitPrice, M.price('put', 7000, 7000, 28, 18));
  assert.throws(() => M.evaluate({ ...s, days: 8 }, 7000));
});

test('Fixed strikes and following strikes rebase without changing the original construction', () => {
  const s = state('collar');
  const fixed = M.rebase(s, 7300, false), follow = M.rebase(s, 7300, true);
  assert.deepEqual(fixed.legs.map(l => l.strike), [7300, 6700, 7150]);
  assert.deepEqual(follow.legs.map(l => l.strike), [7300, 7000, 7450]);
  assert.deepEqual(s.legs.map(l => l.strike), [7000, 6700, 7150]);
  assert.notEqual(M.evaluate(fixed, 7300).legs[1].entryPrice, M.evaluate(s, 7000).legs[1].entryPrice);
});

test('Adding futures contributes $50 per point per signed contract without option premium cash flow', () => {
  const s = state('long-put');
  const before = M.evaluate(s, 7100);
  s.legs.push({ type: 'future', quantity: 2, strike: 7000, dte: 0 });
  const after = M.evaluate(s, 7100);
  near(after.pnl - before.pnl, 10000);
  near(after.entryCash, before.entryCash);
  near(after.exitCash, before.exitCash);
});

test('IV and days-forward affect exit prices but not entry prices', () => {
  const s = state('long-put'), entry = M.evaluate(s, 7000);
  const later = M.evaluate({ ...s, days: 2, shift: 4 }, 7000);
  near(later.legs[0].entryPrice, entry.legs[0].entryPrice);
  assert(later.legs[0].exitPrice > entry.legs[0].exitPrice);
  assert(M.evaluate({ ...s, days: 2 }, 7000).pnl < 0);
});

test('Empty construction is zero; invalid legs and scenarios fail clearly', () => {
  near(M.evaluate({ ...state('long-call'), legs: [] }, 7000).pnl, 0);
  for (const edit of [{ quantity: 0 }, { quantity: 1.5 }, { strike: NaN }, { strike: -1 }, { dte: -1 }, { type: 'stock' }]) {
    const s = state('long-call'); Object.assign(s.legs[0], edit);
    assert.throws(() => M.evaluate(s, 7000));
  }
  assert.throws(() => M.evaluate({ ...state('long-call'), shift: -18 }, 7000));
  assert.throws(() => M.evaluate(state('long-call'), 0));
});
