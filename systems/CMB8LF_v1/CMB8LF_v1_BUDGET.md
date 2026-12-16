# CMB8LF Prototype — Cost Estimate (head-less)

**Price date:** 6 December 2026 · **Status:** honest estimate, **subject to price fluctuations**
**CC BY-NC 4.0 · Chrystal Moon Base**

Prices change almost daily (component shortages, tariffs, exchange rate, stock). This document therefore gives a **price level of 6 Dec 2026 plus an explicit safety margin**. It is a planning figure, not a quotation. Re-check prices at the moment of each order; the BOM is ordered in phases (one leg per month), which also spreads the price risk.

---

## 1. Calculation (from the BOM v6 line items)

| Step | Amount |
|---|---|
| BOM v6 robot total (sum of 12 modules, arithmetic re-checked) | €6,815 |
| − head parts that no longer exist: 2 moteus controllers (2 × €85) | −€170 |
| − 2 surplus motors (BOM lists 2 × GM4108H too many; 8/8/8 needed) | −€44 |
| − 1 RP2350 head module | −€4 |
| − 9th coupling (magnet ring, coil, 2 bearings, pogo, Hall) | −€59 |
| − RGB eyes, pan/tilt servos and bearing (`CMB8LF_v1_HL_BOM.md`) | −€34 |
| + head-less sensing layer (4 surround cameras, multiplexer, windows) | +€129 |
| + allowance for a Lepton thermal-camera breakout/socket board (missing in v6) | +€60 |
| **Head-less robot total (excl. printer)** | **≈ €6,700** |
| Safety margin 20 % (prices, shipping, import duty/VAT on US parts, forgotten small parts) | +€1,340 |
| **Planning figure incl. margin (excl. printer)** | **≈ €8,000** |

The earlier v6 buffer was 10 % (€7,497). We now use 20 % because several items are bought outside the EU and prices move.

Printer is a separate, one-time cost (see BOM v6, printer section).

## 2. Spot checks against today's market (6 Dec 2026)

| Item | BOM price | Found | Verdict |
|---|---|---|---|
| mjbots moteus r4.11 | €85 | mjbots list price $79 at quantity 1; a reseller lists $59 on sale ([reach.dog](https://reach.dog/shop/mjbots-robotic-systems/products/moteus-r4-11), [mjbots price announcement](https://blog-575.pages.dev/tags/moteus_r411)) | BOM is on the cautious side; shipping and import VAT to NL not included |
| NVIDIA Jetson Orin Nano Super Dev Kit | €249 | $249 list price ([NVIDIA](https://blogs.nvidia.com/?p=76556), [DFRobot](https://www.dfrobot.com/product-2900.html)); SparkFun warns of possible price adjustments (tariffs) and showed it out of stock ([SparkFun](https://www.sparkfun.com/products/22098)); marketplace sellers ask $550–$720 | List price matches; **availability and scalper prices are a real risk** |
| FLIR Lepton 3.5 | €180 | MSRP $164 ([FLIR](https://www.flir.com/lepton)); distributor $180 at 100+ ([Future Electronics](https://www.futureelectronics.com/p/semiconductors--analog--sensors--image/500-0771-01-flir-2097190)) | OK. The bare module needs a breakout board; a ready board with the Lepton costs $369.95 ([SparkFun](https://www.sparkfun.com/purethermal-mini-pro-jst-sr-with-flir-lepton-3-5.html)). The €60 allowance above is a guess: [unverified] |

All other lines (motors, cells, bearings, filament, ...) keep the unit prices of BOM v6 and are **[unverified today]**; they were not re-checked item by item.

## 3. Things that make the real total differ

- Currency: the US prices are in dollars.
- Shipping, customs and Dutch VAT on parts bought outside the EU; BOM v6 does not say whether its prices include VAT [unverified].
- Stock: the Jetson in particular has been intermittently out of stock.
- Design changes that are still open: the full-size laser choice does not affect the prototype, but the four-finger hand (instead of the current 3-mode gripper) is not yet in the BOM.

## 4. Known BOM errors still to fix (found while checking)

- Section headers in BOM v6 show old module totals (e.g. "Motors — €2,180" while the lines add up to €2,842). The overview table at the bottom is arithmetically correct (sums to €6,815); the headers are stale.
- BOM v5 total (€3,601) does not match its line items (€3,711).
- The motor table listed 10 × GM4108H and 8 × GM3506; 24 leg joints need 8/8/8 (surplus removed above).
- Electronics review (E-stop does not reach the 25 segment packs, laser interlock depends on software, 5 A BMS vs motor peaks, non-logic-level MOSFET): see the end of `CMB8LF_v1_BOM_v6.md`.
