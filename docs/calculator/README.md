# ES Options Workspace

Use the calculator to answer two questions about an E-mini S&P 500 (ES) futures and options position: **What would I make if I closed it on a chosen day?** And **what would I make if I held it to expiry?**

## Run the calculator locally

The quickest way is to open `docs/calculator/index.html` from your local copy of the repository in a browser. Keep the JavaScript and CSS files beside it. No build step or market data connection is required.

To run it on a local web server instead, use Python 3. From the **repository root**, run:

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs/calculator
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser. You should see **ES Options Workspace** with the **Bull call spread** preset selected. Keep the terminal open while using the calculator; press `Ctrl+C` to stop the server.

## Try a 7,100 call

1. Select **Long call** under **Strategy preset**. Set **ES underlying** to **7,000** and **Entry IV** (implied volatility) to **18%**.
2. In the leg table, set **Qty** to **1**, **Strike** to **7,100**, and **Entry DTE** to **21** trading days. A positive quantity is long; a negative quantity is short.
3. Leave **Days forward** and **IV change** at zero. Click the chart at **7,300**, a 300-point rise from entry. Check that the readout says **Pinned ES 7,300**. Hovering only previews a price; clicking updates the tables. With the chart focused, use ← or → for 10-point steps, or hold Shift for 100-point steps.
4. Read **Scenario price** in the main table: about **269.05 points** per contract. This is the modeled price you could sell the call for with 21 days remaining. **Leg P&L** subtracts the opening premium and converts the difference to dollars at **$50 per point**.
5. Select **Show expiry settlement**. If ES settles at 7,300, the call exercises: you receive one long ES future at 7,100, worth **200 points** at settlement (`7,300 − 7,100`). The expiry table reports **net profit**, not the gross $10,000 exercise value: it also deducts the premium paid at entry.

To see those 200 points in the main table too, move **Days forward** to **21**. With no time remaining, the modeled premium equals the expiry value.

## Explore a strategy

Choose a preset or use **+ Option leg** and **+ ES future** to build your own position. Changing the entry ES price recalculates opening premiums but keeps strikes fixed unless **Move strikes with entry** is checked. **Reload preset at entry price** replaces your edits with the preset’s legs and strikes.

| To answer… | Where to look |
| --- | --- |
| What if I close all legs on the selected day? | Read **Combined position** in the main table. Long options are sold and shorts are bought back at their modeled premiums. **IV change** is in percentage points: +5 moves 18% to 23%. |
| What if ES moves farther? | Read the thick blue curve for combined closing P&L; the thin curves show individual legs. Scroll up to widen the price range or down to zoom in. |
| What if I hold every leg to expiry? | Enable **Show expiry settlement** and read its **Combined** row. The pinned ES price determines settlement; you do not need to advance the days slider. |

At expiry, in-the-money long options exercise and in-the-money short options are assigned. A long call or short put delivers a **long future**; a long put or short call delivers a **short future**. At- and out-of-the-money options expire worthless: the buyer loses the entry premium and the seller keeps it. Delivered futures are valued at settlement; later moves are not included.

For strategies with different expiries, the two views use different assumptions. **Days forward** stops at the first expiry, so later options can still have time value in the closing table. The expiry table instead holds each option to its own expiry and assumes the **same pinned ES settlement price on every expiry date**.

The calculator uses European Black-76 model premiums, not live quotes. Dollar P&L excludes fees, slippage, financing, and margin.
