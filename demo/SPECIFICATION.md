# Afion International — Apparel Export ERP
## Complete Build Specification

Exhaustive inventory of everything built in `index.html` — every page, table column, KPI,
form field, component, function, colour token and interaction. Minor to major.

Companion documents: `guide.md` (business walkthrough, English) and
`guide-hinglish.md` (same, Hinglish).

---

# PART A — TECHNICAL FOUNDATION

## A1. File facts

| Item | Detail |
|---|---|
| **Deliverable** | One file: `index.html` |
| **Size** | ~130 KB (~2,185 lines) |
| **Composition** | `<style>` block (lines 7–755) + markup (756–835 region) + `<script>` block (761–2182) |
| **Dependencies** | **Zero.** No framework, no library, no CDN script, no build step, no npm, no bundler |
| **External requests** | Exactly one: Google Fonts (Outfit + Roboto Slab). Everything else is inline |
| **Runs by** | Double-clicking the file. No server, no install |
| **Browser support** | Any modern browser (Chrome, Edge, Firefox, Safari). Uses `color-mix()`, `:has()`, CSS variables, template literals |
| **Persistence** | `localStorage` — 2 keys: `afion-theme`, `afion-rail` |

## A2. Architecture

Hash-based single-page application, no router library:

```
location.hash  →  render()  →  PAGES[key](arg)  →  innerHTML into #page
```

- `render()` reads `location.hash`, splits on `:` into `key` and `arg`
  (so `#order:AFI-1042` → key `order`, arg `AFI-1042`).
- Unknown keys fall back to the dashboard — no broken screens.
- Every page is a pure function returning an HTML string. 16 page functions in the `PAGES` object.
- After each render: scroll resets to top, breadcrumb rebuilds, active nav item re-flags,
  mobile drawer closes, and `runPlan()` fires if the route is Material Planning.
- `go(hash)` is the single navigation helper used by every clickable row.

**Boot sequence (in order):** build nav HTML from `NAV` → bind hashchange → bind menu button
→ bind rail toggle → bind scrim → bind theme toggle → bind keyboard shortcuts → restore
theme from localStorage → restore rail state → `render()` → optional selftest.

## A3. Global DOM skeleton

```
body
├── .app
│   ├── aside#sidebar        .brand (.brand-mark, .brand-text) + nav#nav
│   └── .main
│       ├── header.topbar    #menuBtn, #railBtn, #crumb, .live-chip, .search, .top-actions
│       └── main#page        ← every page renders here
├── .scrim#scrim             modal backdrop
├── .modal-wrap#modalWrap    → .modal#modal
└── .toasts#toasts           toast stack
```

## A4. Complete JavaScript function list (28 functions/helpers)

### Number & string formatting
| Function | Purpose |
|---|---|
| `n0(v)` | Integer with Indian grouping — `1,44,000` |
| `n2(v)` | 2-decimal with Indian grouping — `₹112.50` |
| `inr(v)` | Smart Indian currency: ≥1 crore → `₹9.89 Cr`, ≥1 lakh → `₹79.68 L`, else `₹96,000` |
| `usd(v)` | Legacy dollar-scale figures converted and displayed in ₹ at FX 83 |
| `initials(s)` | "Zara Home" → `ZH`, max 2 chars, for avatars/thumbs |

### Component builders
| Function | Purpose |
|---|---|
| `ic(name, cls)` | Returns an inline SVG icon from the `I` map (30 icons) |
| `pill(text, tone)` | Status pill; auto-picks colour from `STAGE_TONE` if tone omitted |
| `bar(pct, tone)` | Progress bar + percentage label, clamped at 100% |
| `kpi(obj)` | KPI card — icon, label, value, unit, trend chip, footnote, sparkline |
| `head(t, s, actions)` | Page header — title, subtitle, action buttons |
| `table(cols, rows, opts)` | Full data card — title, subtitle, search box, filter chips, sticky-header table |
| `dlegend(items, opts)` | Donut legend rows with % share and animated mini bars |

### Charts (all hand-drawn SVG, no chart library)
| Function | Purpose |
|---|---|
| `lineChart(labels, series, opts)` | Multi-series smooth line/area chart. Midpoint-bezier smoothing, gridlines, dots, value labels, dashed comparison series, optional area fill |
| `bars(data, opts)` | Vertical bar chart with gridlines, per-bar colour, value labels, dimmed forecast bars |
| `donut(segs, opts)` | Interactive donut — gapped segments, background track, live centre readout, custom formatter and caption |
| `spark(vals, colour)` | 90×28px sparkline with area fill, used inside KPI cards |

### Interaction
| Function | Purpose |
|---|---|
| `donutHover(el)` | Swaps donut centre text to the hovered segment's value and `LABEL — %` |
| `donutLeave(el)` | Restores centre to total + caption |
| `dlFocus(row, i)` | Legend row hover → highlights the matching donut segment |
| `dlBlur(row)` | Clears legend-driven highlight |
| `filterTable(input)` | Live free-text row filter, case-insensitive, scoped to its own card |
| `chipFilter(btn)` | Status chip filter; "All" clears. Sets active chip state |
| `openModal(key)` | Builds modal from the `F` form registry, applies `wide` for order/invoice, fades in |
| `closeModal()` | Hides modal + scrim |
| `toast(msg)` | Slide-in confirmation, auto-removes after 3.6s |
| `setRail(on)` | Collapses/expands sidebar, moves nav labels into `title` tooltips, persists choice |
| `go(hash)` | Navigate |
| `render()` | The router |

### Business logic
| Function | Purpose |
|---|---|
| `stockState(row)` | Returns stock status: Out of Stock / Short for Orders / Below Reorder / Healthy |
| `planRows(style, qty)` | **The real calculation.** BOM explosion — see A6 |
| `runPlan()` | Reads the planner inputs, calls `planRows`, renders the output table + totals |
| `selftest()` | 5 console assertions on the planning maths (run with `index.html?selftest`) |

## A5. Icon set — 30 hand-written SVG paths

All icons are 24×24 stroke paths in the `I` object, rendered at 1.7 stroke width with round
caps and joins. No icon font, no SVG sprite file.

`dash`, `sample`, `order`, `stock`, `calc`, `cart`, `tag`, `vendor`, `job`, `factory`,
`pack`, `ship`, `pay`, `chart`, `gear`, `plus`, `down`, `check`, `alert`, `info`, `eye`,
`clock`, `x`, `doc`, `print`, `truck`, `plane`, `refresh`, `filter`, `search`

Unknown icon names fall back to `info` rather than rendering blank.

## A6. The one piece of real business logic

`planRows(style, qty)` — used by Material Planning and mirrored on the Order Detail BOM table:

```
For each material line in the style's bill of material:
  required   = ceil( per_piece × quantity × (1 + wastage% / 100) )
  free_stock = stock_qty − reserved_qty
  shortfall  = max( required − free_stock , 0 )     ← never negative
  buy_cost   = shortfall × material_rate
```

Guarded behaviours:
- Unknown style → returns zero rows (no crash).
- Missing material in stock master → treated as `{qty:0, res:0, rate:0}`.
- Quantity 0 → requirement 0, and any shortfall shown is stock **already over-committed to
  other orders** (a deliberate, tested edge case).
- Blank/negative quantity input is coerced to 0.

Verified by `selftest()` with 5 assertions covering requirement maths, free-stock maths,
non-negative shortfall, the zero-quantity case, and the unknown-style case.

## A7. Demo dataset (9 arrays, all interlinked by order ID)

| Dataset | Records | Fields per record |
|---|---|---|
| `ORDERS` | 8 | id, style, brand, brand colour, description, qty, cut qty, fabric, stage, progress %, ship date, value, payment method, mode, priority |
| `SAMPLES` | 6 | id, style, brand, 2 swatch colours, description, status, round no, sent date, + **nested round history** (title, detail, state) |
| `STOCK` | 16 | code, item, category, UOM, qty, reserved, reorder level, rate, godown location, supplier |
| `POS` | 6 | id, item, supplier, qty, linked order, value, PO date, ETA, status, received % |
| `VENDORS` | 8 | name, process category, location, rate, active jobs, on-time %, rating, daily capacity |
| `JOBS` | 7 | challan no, order, vendor, process, material, sent qty, received qty, completion %, out date, due date, status |
| `DISPATCH` | 4 | invoice no, order, brand, mode, cartons, gross weight, route, value, date, status, **document list** |
| `PAYMENTS` | 5 | order, brand, amount, method, bank & terms, reference, due date, status, received % |
| `BOM` | 3 styles | style name + per-piece rows (code, item, per-piece qty, UOM, wastage %) |

**Real-world texture deliberately included:** 6 buyers with their actual brand colours
(Zara Home, H&M, Primark, Next, Decathlon, C&A, Tesco F&F, Mango), 16 real material codes
(`FAB-0121`, `ACC-0223`, `PKG-0309`…), 8 vendor process categories, real ports
(Nhava Sheva, Mundra, Delhi Air Cargo → Antwerp, Barcelona, Felixstowe, Manchester),
real bank terms (`HSBC · LC 90 days`), real document names (BL, COO, GSP Form A),
and genuine trade metrics (DHU, 4-point fabric inspection, FOB, Incoterms).

**Intentional problem states seeded in the data** so the demo has something to *show*:
- `FAB-0162` Viscose Crepe — qty 0, blocks order AFI-1037
- `ACC-0223` Hang Tags — reserved 12,000 vs stock 9,800 → negative free stock
- `PKG-0309` BOPP Tape — 180 rolls vs 240 required → packing shortfall
- `JW-0768` — overdue challan at Perfect Finish Studio
- Production lines 7 & 8 — idle, with reasons
- `DRAFT-0183` — invoice with only 2 of 6 documents ready

---

# PART B — EVERY PAGE IN DETAIL

## B0. Global shell (present on all 16 pages)

### Sidebar
- 266px wide, charcoal gradient (`#24242f → #1e1e2c → #191923`), sticky full-height.
- **Brand block** — 40px orange gradient logo mark "AI", company name (Roboto Slab),
  "Apparel Export ERP" caption, bottom hairline divider.
- **15 nav items in 5 groups:** Merchandising (3), Materials (4), Production (3),
  Export & Finance (3), System (2).
- **Count badges:** Samples 6, Orders 18, Purchase Orders 4, Accessories 2 (red `hot` variant).
- **Active item:** orange left marker bar, orange icon, gradient background tint, weight 600.
- **Hover:** background lift, 2px slide right, icon opacity to full.
- **Collapsed rail (78px):** labels/badges/brand text hidden, icons centred and enlarged to
  19px, group headings become 1px divider lines, nav labels become native tooltips, and the
  red alert badge survives as a dot on the icon. Choice persisted.
- Nav is scrollable but tuned so all 15 items fit without scrolling from 768px height up;
  scrollbar is hidden entirely.

### Topbar (64px, sticky, blurred translucent)
| Element | Detail |
|---|---|
| `#menuBtn` | Hamburger, mobile only (<980px) |
| `#railBtn` | Sidebar collapse toggle; title flips Collapse/Expand |
| `#crumb` | `Group / Page / Record` — auto-built, bold last segment |
| `.live-chip` | `● Unit 1 · Noida · Live` — teal, pulsing dot, tooltip "78% capacity utilised". Hidden on mobile |
| `.search` | 340px, magnifier icon, `Ctrl K` kbd hint, placeholder covers style/order/vendor/PO |
| `#themeBtn` | Light ⇄ dark toggle, persisted |
| Alerts bell | Red badge showing 5 |
| `.user` | Avatar `SM`, name "Saurav Mishra", role "Merchandising Head". Text hidden on mobile |

### Keyboard
- `Ctrl/Cmd + K` — focus global search
- `Escape` — close modal

---

## B1. Dashboard — `#dashboard`

**Hero banner** (charcoal gradient, orange + teal radial auras):
- Greeting "Good morning, Saurav 👋", subtitle "Season A/W 2026 · Everything from sampling to payment, in one place"
- 3 actions: Export (toast), New Sample (modal), Create Order (modal)
- 5 stat columns, divider-separated: **18 Live Orders** (with +3 chip) · **Pieces in WIP**
  (computed) · **4 Shipments Due Aug** · **94.2% On-Time Delivery** · **78% Unit 1 Capacity**

**4 KPI cards:**
| KPI | Value | Extras |
|---|---|---|
| Live Order Value | ₹ sum of all non-closed orders | +18.4% up chip, "vs last season", sparkline |
| Pieces in Production | sum of open order qty | +6.1% up, "across 6 orders", purple sparkline |
| Material Shortfall | count of non-healthy stock rows | "3 critical", "blocking 2 orders" |
| Payment Receivable | ₹ sum of unreceived portions | "LC 62%" flat chip, "2 LC · 1 T/T open", teal sparkline |

**Order Pipeline card** — 7-step stepper with live counts: Sampling (6 styles, done),
Order Confirmed (18 orders, done), Material (2 pending, now), Job Work (7 out, now),
Production (4 running, now), Packing (1 order), Dispatch (1 draft). Current steps pulse.
Header carries a "This season" chip.

**Dispatch trend line chart** — 2 series over Apr–Oct: this season (solid orange, area fill,
7 labelled points 1.86L…1.98L) vs last season (dashed charcoal). Legend + "Sep–Oct projected" note.

**Production Split donut** — 5 segments (Material Pending 15,000 · Cutting 24,000 ·
Stitching 12,000 · Finishing 36,000 · Packing 9,000), centre `96,000 / TOTAL PCS`,
interactive hover, legend with % shares and mini bars.

**"Needs Your Action" list** — 5 rows, each with a tone-coded icon and a click-through target:
| Item | Detail | Goes to |
|---|---|---|
| Viscose Crepe out of stock | AFI-1037 blocked · PO-2291 in transit, ETA 19 Aug | Purchase Orders |
| Hang tags short by 2,200 pcs | Order AFI-1041 packing at risk | Stock |
| JW-0768 overdue at Perfect Finish | 29,800 sent · 24,100 received | Job Work |
| SMP-318 awaiting buyer comments | Size set sent 08 Aug · Mango · 5 days elapsed | Samples |
| Invoice draft pending AFI-1039 | Air 22 Aug · docs 2 of 5 ready | Dispatch |

**Live Orders table** (6 rows, clickable): Order (+ style code), Buyer (avatar + description),
Qty, Stage pill, Progress bar, Ship By (+ mode pill). "View all" button.

---

## B2. Sample Development — `#samples`

**KPIs:** Active Sample Styles 6 (3 buyers) · Awaiting Buyer Comments 2 (avg 4.5 days
response) · Approved → Order Ready 1 (SMP-317 · H&M) · Avg Rounds per Style 2.4 (target ≤ 2.0)

**Actions:** Buyer filter, New Sample Request

**6 sample cards** in a 3-column grid, each containing:
- Gradient fabric/colour swatch (52×62px, unique 2-colour gradient per style)
- Style number (heading), product description, sample ID (mono) · buyer
- Status pill: In Sampling / Client Review / Revision / Approved / Rejected
- **Round-by-round timeline** with done/now/pending dots and real buyer feedback, e.g.
  *"Round 1 Proto sample — Sent 12 Jul · Fit rejected: sleeve length +2cm, collar reshape"*
- Footer: "Round N · last sent DATE" + actions — **Convert to Order** (gold) if approved,
  else **Log Comment** and **New Round**

The 6 seeded styles cover every state: 3-round Client Review (Mango), Approved and ready
(H&M), Revision with extra colourways (Primark), fresh In Sampling (Next), wash-standard
review (C&A), and a Rejected/dropped style (Tesco F&F).

---

## B3. Orders — `#orders`

**KPIs:** Total Orders 18 · Order Quantity (sum, pcs) · Order Value (₹ FOB) · Shipments This Month 4

**Actions:** Export, Create Order

**Table — 11 columns:** Order/Style · Buyer & Description (brand avatar) · Fabric ·
Order Qty · Cut Qty · Stage pill · Progress bar · Ship By (+ priority pill) · Value ·
Terms (payment + mode pills) · row action (view)

**Filter chips (8):** All, Material Pending, Cutting, Stitching, Finishing, Packing,
Dispatched, Closed. Plus free-text search on order/style/buyer.

---

## B4. Order Detail — `#order:<id>`
*Drill-down page, not in the sidebar. Reached from any order row anywhere in the system.*

**Header:** `AFI-1042 · AF-2451` with buyer and description. Actions: Close, Send Job Work,
Create Invoice.

**9-stage lifecycle stepper:** Order Confirmed → Material Sourcing → Job Work → Cutting →
Stitching → Finishing → Packing → Dispatch → Payment. Position derived from the order's
stage; completed steps show ticks, current pulses, rest show "Pending".

**KPIs:** Order Quantity (+ pcs cut) · FOB Value (+ payment · mode) · Ship Date (+ priority)
· Completion % (+ stage name)

**Bill of Material table — 6 columns:** Material (+ code) · Per Pc · Waste % · Required
(computed for this order) · Free Stock · Available/Shortfall pill. Header links to the planner.

**Size Breakdown card:** S 12% · M 24% · L 28% · XL 22% · 2XL 10% · 3XL 4% — as bars with
actual computed piece counts.

**Order Activity timeline — 9 entries:** sample approved → fabric PO raised (21,500 mtr,
PO-2287) → fabric received & inspected (4-point, 96% pass) → dyeing job work (JW-0773,
6,200 kg back) → cutting complete (12,000 pcs) → stitching in progress (Line 3 & 4,
7,400 done) → finishing pending → packing pending → dispatch pending.

---

## B5. Stock & Inventory — `#stock`

**KPIs:** Stock Value (₹, computed qty×rate over 16 SKUs, sparkline) · Below Reorder/Out
(computed) · Open Purchase Orders (computed) · Reserved for Orders 71%

**Actions:** Receive (GRN), Raise PO, Add Stock

**Alert banner** naming the 3 actual problems with an inline **Generate 3 POs** button.

**Material Master table — 11 columns:** Code/Material · Category pill (Fabric purple /
Accessory blue / Packing gold) · In Stock (+UOM) · Reserved · **Free** (red bold when
negative) · Reorder Level · Status pill · Rate (₹) · Location · Supplier · row actions
(add stock, raise PO)

**Status logic:** qty 0 → Out of Stock · free < 0 → Short for Orders · qty ≤ reorder →
Below Reorder · else Healthy

**Filter chips:** All, Fabric, Accessory, Packing. Search on material/code.

---

## B6. Material Planning — `#planning`
*The only page with live working calculation.*

**Input card:** Style dropdown (3 styles from BOM) · Order Quantity (default 12,000,
recalculates on every keystroke) · Plan Against Order dropdown · info note explaining
one-click PO conversion.

**Output card (live):** Header shows style name · quantity · "N material lines, N shortfalls".
Right side shows either a gold **Raise N PO** button or an "All material available" badge.

**Table — 8 columns:** Material (+code) · Per Pc · Waste · Required · Free Stock ·
Shortfall (red) · Buy Cost · Status pill. **Footer row: total estimated procurement cost.**

---

## B7. Purchase Orders — `#po`

**KPIs:** Open POs (computed) · Open PO Value (₹, computed) · Arriving in 7 Days 2
(PO-2290 · PO-2291) · On-Time Supply 92%

**Actions:** Receive Goods, New Purchase Order

**Table — 11 columns:** PO No (mono) · Material · Supplier · Quantity · For Order (link) ·
Value · PO Date · ETA · Received bar · Status pill · action (GRN button if pending,
print if received)

**Filter chips:** All, Ordered, In Transit, Partially Received, Received

---

## B8. Accessories — `#accessory`

**KPIs:** Accessory SKUs (computed) · Short for Orders (computed) · Accessory Stock Value
(₹ computed) · Avg Lead Time 9 days

**Two side-by-side tables:**
1. **Accessory Stock** — Accessory (+code · supplier) · Free (red if negative) · Reserved ·
   Status · reorder action
2. **Requirement by Order** — 5 orders with plain-language accessory specs
   (e.g. *"12 buttons + 1 label + 1 tag + poly bag per pc"*) and
   Available / Shortfall / Not Ordered status

---

## B9. Vendors — `#vendors`

**KPIs:** Active Vendors 8 (8 process categories) · Open Job Work (computed) · Avg On-Time
92% · Job Work Payable ₹18.46 L

**Actions:** Rate Card export, Add Vendor

**Table — 9 columns:** Vendor (orange gradient avatar + GSTIN) · Process pill · Location ·
Rate · Capacity · Active Jobs · On-Time bar · Star Rating (gold pill) · Send action

**8 vendors covering 8 processes:** Shakti Dyeing (Dyeing, Panipat, ₹34/kg, 96% OT, 4.8★),
Kalpana Printers (Printing), Sri Softex (Softing), Zaid Embroidery (Embroidery),
Precision Cutting (Cutting, 99% OT), Anand Stitching (Stitching, 87% OT),
Perfect Finish (Finishing), Blue Wave (Washing)

**Filter chips (9):** All + every process category

---

## B10. Job Work / Outsourcing — `#jobwork`

**KPIs:** Material Outside 40,200 units (4 vendors) · Received Back 71% · Overdue Challans 1
(JW-0768, 2 days late) · Avg Turnaround 11 days (target 9)

**Actions:** Receive Back, New Job Work Challan

**Table — 11 columns:** Challan (mono) · Order (link) · Vendor · Process pill ·
Material Issued · Sent Qty · Received · Completion bar · Out → Due dates · Status pill ·
action (Receive if open, print if done)

**Explainer note** on the page describing the GST-compliant non-sale challan flow —
issue → vendor process → inward receipt adds material back against the same order.

**Filter chips:** All, In Process, Received, Overdue

---

## B11. Production Floor — `#production`

**KPIs:** Today's Output 6,840 pcs (+9.2%, target 6,500, sparkline) · DHU 3.1%
(−0.6, defects per 100 units) · Manpower Present 412/448 (92% attendance) ·
Lines Idle 2 (Line 7, 8 — waiting fabric)

**Actions:** Daily Report, Log Production

**Kanban board — 4 columns** (Cutting, Stitching, Finishing, Packing), each with a tone-coded
icon, title, card count, and a "+ Log" button. Cards carry: order ID, buyer pill, product
description, progress bar, pieces-done/total, 3 stacked team avatars, and an
On track / Blocked pill. Cards click through to the order. 6 cards total, including
AFI-1037 shown as **Blocked — material**.

**Line-wise production table — 8 columns:** Line · Order (link) · Operation · Planned ·
Actual · Efficiency bar · Supervisor · Status pill. 8 lines including 2 idle with reasons
(awaiting fabric, changeover). Line 3 deliberately shows 103% efficiency.

---

## B12. Packing & Cartons — `#packing`

**KPIs:** Cartons In Stock 2,100 (1,650 reserved) · Packing Shortfall 1 (BOPP tape, 60 rolls
short) · Cartons To Build 790 · Packed Today 1,240 pcs (AFI-1039 · 62 cartons)

**Actions:** Order Packing Material, Packing List

**Two tables:**
1. **Packing Material Check** — 6 materials (export carton, poly bag, BOPP tape, silica gel,
   corner protector, shipping mark sticker): In Stock · Required · **Balance** (red if
   negative) · Sufficient/Reorder Now pill
2. **Carton Plan by Order** — 4 orders: Pack Ratio (solid colour / ratio pack 1-2-2-1 /
   ratio 2-2-1) · Pcs per Carton · Cartons · Status

---

## B13. Dispatch & Export Documents — `#dispatch`

**KPIs:** Shipments FY 24 (19 sea · 5 air) · By Air 21% · By Sea 79% (Nhava Sheva & Mundra)
· Docs Pending 3

**Actions:** E-Way Bill (generates a mock EWB number), Create Invoice

**Table — 11 columns:** Invoice No (mono) · Order/Buyer (link) · Mode pill · Route ·
Cartons · Gross Wt · Invoice Value · Date · **Document chips** · Status pill · download action

**Document Checklist card** (AFI-1039, Air) — 6 documents with per-item state and action:
Commercial Invoice ✓, Packing List ✓, E-Way Bill (pending), Airway Bill (pending),
Certificate of Origin (pending), GSP/Form A (pending)

**Shipment Tracking timeline** (AFI-1038) — factory stuffing (640 cartons, seal MSCU7741) →
customs clearance Nhava Sheva (shipping bill 4471209) → shipped on board MV Ever Ace
(BL MEDU8812445) → in transit Suez (ETA Antwerp 02 Sep) → delivered (pending)

**Filter chips:** All, Air, Sea, Docs In Progress, Delivered

---

## B14. Payments (LC / T-T) — `#payments`

**KPIs:** Received FY 26-27 (₹ computed, +22%, sparkline) · Outstanding (₹ computed,
3 invoices open) · LC Under Negotiation 2 (HSBC 60 & 90 days) · Avg Realisation Days 41
(LC 58 · T/T 22)

**Actions:** Reconcile, Record Receipt

**Table — 9 columns:** Order/Buyer (link) · Invoice Value · Method pill (LC purple /
T-T blue) · Bank & Terms · Reference · Due Date · Received bar · Status pill ·
action (Record if open, print voucher if received)

**Receipts by Method chart** — LC ₹2.7 Cr · T/T ₹3.7 Cr · Advance ₹98 L · Pending ₹5.2 Cr

**LC Milestones timeline** (LC-885003, Zara Home) — LC received & checked (22 Jul, HSBC,
60 days from BL) → amendment, latest shipment date extended to 20 Sep → goods shipped &
docs prepared (pending) → documents negotiated at bank (pending) → payment credited
(expected 10 Dec 2026)

**Filter chips:** All, LC, T/T, Awaited, Partial, Received

---

## B15. Reports & Analytics — `#reports`

**KPIs:** On-Time Delivery 94% (+3%, last 12 shipments) · Capacity Utilised 78%
(240 machines) · Fabric Wastage 4.6% (−0.4, target 4.0%) · Gross Margin 23.8%
(+1.2, FOB vs cost)

**Action:** Download PDF

**Dispatch & Payment Realisation Trend** — full-width line chart, dispatched pieces (orange,
area fill) vs realised value (teal, dashed), Monthly/Quarterly chips

**Buyer-wise Order Value** — bar chart across 6 buyers (₹2.3 Cr Zara … ₹1.3 Cr Primark)

**Process Cost Split** — interactive donut, centre `₹18.46 L / TOTAL SPEND`:
Stitching ₹8.42 L (46%) · Dyeing ₹4.26 L · Printing ₹3.18 L · Finishing ₹1.84 L ·
Washing ₹76,000

**Standard Reports register — 7 runnable reports:**
| Report | Description | Frequency |
|---|---|---|
| Order Status Summary | Stage-wise position of every live order | Daily |
| Material Consumption vs Standard | Actual issue against BOM per order | Per order |
| Job Work Pending Register | Material lying with vendors, ageing wise | Weekly |
| Production Efficiency & DHU | Line-wise output, efficiency and quality | Daily |
| Stock Ageing & Reorder | Slow moving fabric and reorder suggestion | Monthly |
| Export Realisation (LC / T-T) | Invoice to payment realisation days | Monthly |
| Buyer Profitability | FOB value vs total landed cost per style | Per order |

---

## B16. Users & Settings — `#settings`

**Action:** Invite User

**Team & Roles table** — User (avatar + auto-generated email) · Role pill · Modules · Status:
| User | Role | Modules | Status |
|---|---|---|---|
| Saurav Mishra | Merchandising Head | Samples, Orders, Reports | Active |
| Meena Kapoor | Store Manager | Stock, PO, GRN | Active |
| Amit Prasad | Production Manager | Production, Job Work | Active |
| Sunita Rao | Accounts | Payments, Invoices | Active |
| Vikram Singh | Admin | All modules | Active |
| Neha Gupta | Sampling Incharge | Samples only | Invited |

**Company & Export Setup form — 7 fields:** Legal Name (Afion International Pvt. Ltd.) ·
IEC Code (0512345678) · GSTIN (09AAFCA1234B1Z5) · Currency (INR/USD/EUR) · Default Port
(Nhava Sheva INNSA1 / Mundra / Delhi Air Cargo) · Financial Year (2026-27 / 2025-26) ·
Registered Address (textarea). Note: "Changes apply to newly generated documents."

---

# PART C — ALL 10 FORMS, FIELD BY FIELD

Every form: opens over a blurred scrim, closes on Escape / Cancel / X / scrim click,
confirms with a specific toast message. Order and Invoice use the wide (900px) variant.

### C1. New Sample Request — 9 fields
Buyer/Brand (5 options) · Style No · Product Description · Sample Type (Proto / Fit /
Size Set / PP) · No. of Pieces · Target Send Date · Fabric Required · Colourways ·
Buyer Comments/Tech Pack Notes
→ *"Sample request SMP-319 created"*

### C2. Create Order — 12 fields + 6 size inputs
Approved Sample · Style No · Buyer PO No · Order Quantity · Fabric Type · FOB Price/pc (₹) ·
Ship Date · Payment Terms (LC 60 days / LC at sight / T/T 30% advance) · Shipment Mode
(Sea / Air) · Priority (Normal / High / Urgent) · **Size Breakdown % across S–3XL (6 inputs)** ·
Description & Special Instructions
→ *"Order AFI-1043 created and material planning triggered"*

### C3. Add / Adjust Stock — 9 fields
Category (Fabric / Accessory / Packing) · Material (all 16 SKUs) · Quantity ·
UOM (mtr/kg/pcs/set/roll) · Rate (₹) · Godown Location (4 options) · Supplier ·
Against PO (None + all POs) · Remarks (lot no, inspection result, shade batch)
→ *"Stock entry posted · material master updated"*

### C4. Raise Purchase Order — 9 fields
Supplier (4 options) · Against Order (all 8 orders) · Material (all 16 SKUs) · Quantity ·
Rate (₹) · Expected Delivery · Payment Terms (30 days credit / Advance / 50-50) ·
Delivery At (Unit 1 Noida / Directly to dyeing vendor) · Specification & Notes
→ *"PO-2292 raised and emailed to supplier"*

### C5. Goods Receipt (GRN) — 7 fields
Receive Against (Purchase Order / Job Work Challan return) · Document (dynamically lists
open POs **and** open challans) · Received Quantity · Rejected/Short · Inspection Result
(Passed 4-point / Passed with deviation / Rejected) · Store Location · Remarks
→ *"Receipt posted · stock and order status updated"*

### C6. New Job Work Challan — 9 fields
Against Order · Process (all 8 categories) · Vendor (all 8, with category) · Rate ·
Material Issued (all SKUs) · Issue Quantity · Issue Date · Expected Return ·
Process Instructions (shade reference, print repeat, wash standard)
→ *"Challan JW-0775 issued · material marked outside factory"*

### C7. Log Production — 8 fields
Order (open orders only) · Stage (Cutting / Stitching / Finishing / Packing) ·
Line/Section · Date · Output Quantity · Rejection/Alter · Manpower · Supervisor
→ *"Production logged · order progress updated"*

### C8. Add Vendor — 8 fields
Vendor Name · Process Category (8 options) · City · GSTIN · Rate · Daily Capacity ·
Contact Person · Phone
→ *"Vendor added to master"*

### C9. Create Export Invoice — 10 fields + 6 document toggles
Order · Invoice Date · Shipment Mode (Air / Sea) · Port of Loading · Port of Discharge ·
**Incoterm (FOB / CIF / CNF / EXW)** · Cartons · Gross Weight · Invoice Value (₹) ·
Payment Method · **Documents To Generate — 6 selectable chips** (Commercial Invoice,
Packing List, E-Way Bill, Delivery Challan, Certificate of Origin, GSP Form A; first 4 pre-selected)
→ *"Invoice AFI/EXP/26-27/0183 generated with packing list & e-way bill"*

### C10. Record Payment Receipt — 9 fields
Invoice/Order (with amounts) · Method (LC / T/T) · Amount Received (₹) ·
**Exchange Rate (₹/$)** · Bank (HSBC EEFC / ICICI / SBI Export Cell) · Credit Date ·
**Reference / BRC No** · **Bank Charges (₹)** · Remarks
→ *"Receipt recorded · order marked for closure"*

---

# PART D — DESIGN SYSTEM

## D1. Colour tokens

Star Admin 2 Pro palette. 26 CSS variables on `:root`, all redefined for dark theme.

| Token | Light | Dark | Used for |
|---|---|---|---|
| `--bg` | `#f6f4f1` | `#15151f` | Page background (warm Athens grey) |
| `--surface` | `#ffffff` | `#1e1e2c` | Cards, modals |
| `--surface-2` | `#faf8f5` | `#1a1a26` | Table headers, insets |
| `--border` | `#eae6df` | `#2e2e40` | All borders |
| `--text` | `#1e1e2c` | `#ecedf3` | Body text |
| `--muted` | `#6f707f` | `#9c9eb0` | Secondary text |
| `--faint` | `#a2a3b0` | `#6e7083` | Tertiary text |
| `--accent` | `#e0813f` | `#f29f67` | Primary orange |
| `--accent-soft` | `#fdeee2` | `#332417` | Orange tint backgrounds |
| `--gold` / soft | `#a8850a` | `#e0b50f` | Gold accents |
| `--ok` / soft | `#279e97` | `#4cc8c1` | Success (teal) |
| `--warn` / soft | `#a8850a` | `#e0b50f` | Warnings |
| `--bad` / soft | `#c02b3f` | `#ff7d90` | Errors, shortfalls |
| `--info` / soft | `#2f7fdb` | `#5da9f6` | Info (blue) |
| `--purple` / soft | `#52527a` | `#a9abc7` | Neutral category |
| `--ink` | `#1e1e2c` | `#a9abc7` | Chart charcoal series (auto-flips) |
| `--shadow` / `-lg` | — | — | Two elevation levels |
| `--r` | `14px` | | Card radius |
| `--sidebar` | `266px` | | Sidebar width |

**Raw palette hexes used in charts and gradients:** `#F29F67` (orange), `#1E1E2C`
(charcoal), `#3B8FF3` (blue), `#34B1AA` (teal), `#E0B50F` (gold)

**Preserved non-palette colours (deliberate):** buyer brand colours (Zara `#111827`,
H&M `#c8102e`, Primark `#0b4ea2`, Next `#1f2937`, Decathlon `#0082c3`, C&A `#e2001a`,
Tesco `#00539f`, Mango `#0f172a`) and 6 pairs of garment swatch gradients — these
represent real-world items, not UI.

## D2. Typography
- **Outfit** (variable 100–900) — all UI: nav, tables, buttons, labels, forms, chart labels
- **Roboto Slab** (variable 100–900) — page titles, hero heading, card/modal titles, brand
  name, KPI values, hero stats, donut centre readout
- Fallbacks: `Segoe UI → system-ui` for sans, `Rockwell → Georgia → Times` for slab
- Variable axes let the design use exact weights of 600/650/680/700/750/800
- Codes and reference numbers use `tabular-nums` + letter-spacing (no third typeface)
- `font-optical-sizing: auto`, `-webkit-font-smoothing: antialiased`

## D3. Component inventory (24 components)

| Component | Classes | Notes |
|---|---|---|
| KPI card | `.kpi` + tone | Tone-coded top strip + corner glow, hover lift, icon tilt |
| Status pill | `.pill` + 7 tones | Auto dot; `.plain` variant removes dot |
| Progress bar | `.bar`, `.bar-row` | 4 tones, % label, tabular figures |
| Data table | `.tbl-wrap`, `.tbl-tools` | Sticky header, hover row + orange inset marker, `.num` right-align |
| Search + chips | `.tbl-search`, `.chip` | Live filter, active chip state |
| Card | `.card`, `.card-h`, `.card-b` | Hover shadow deepen + border tint |
| Stepper | `.step`, `.step-dot` | done/now/pending; current step pulses |
| Timeline | `.timeline`, `.tl` | Vertical rail, done/now states |
| Kanban | `.kanban`, `.kcol`, `.kcard` | Hover lift, count badge, stacked avatars |
| Sample card | `.sample-card`, `.sc-swatch` | Gradient swatch with gloss overlay |
| Form field | `.field`, `.form-grid`, `.size-grid` | Focus ring, hints, full-width span |
| Modal | `.modal`, `.scrim`, `.modal-h/b/f` | Blur backdrop, scale-in, scrollable body, wide variant |
| Toast | `.toast` | Slide-in, coloured left border, auto-dismiss |
| Note/alert | `.note` + info/ok | Icon + rich text + inline action |
| List row | `.li`, `.li-ico`, `.li-txt` | Used by action list and doc checklist |
| Avatar / thumb | `.avatar`, `.thumb`, `.stack-av` | Initials, ring + shadow, overlapping stack |
| Hero | `.hero`, `.hero-stats` | Gradient + dual auras + divider stats |
| Icon button | `.icon-btn`, `.badge` | Notification badge |
| Buttons | `.btn` + primary/gold/ghost/sm/danger | Gradient + inner highlight, hover lift |
| Live chip | `.live-chip`, `.dot-live` | Pulsing status |
| Legend | `.legend`, `.dl2` | Simple and share-bar variants |
| Donut | `.donut-svg`, `.dseg` | Interactive segments |
| Nav | `.nav-item`, `.nav-group`, `.n-tag` | + collapsed rail variants |
| Grid | `.g2 .g3 .g4 .g-32 .g-23 .span2` | Responsive layout primitives |

## D4. Animations & micro-interactions

**6 named keyframes:** `rise` (staggered page-section entry, 4 stagger steps) ·
`donutIn` (scale + rotate) · `dlGrow` (legend share bars) · `tin` (toast slide-in) ·
`stepPulse` (current pipeline stage) · `liveBlink` (live status dot)

**6 CSS transition effects:** card hover shadow-deepen + border tint · KPI hover lift +
icon tilt · button hover lift · nav item slide · kanban card lift · modal scale-in

## D5. Responsive breakpoints
| Width | Changes |
|---|---|
| **> 1240px** | Full layout: 4-col KPIs, 4-col kanban, asymmetric content grids |
| **≤ 1240px** | KPIs → 2 cols, content grids → 1 col, kanban → 2 cols |
| **≤ 980px** | Sidebar → slide-in drawer + hamburger; rail toggle, live chip and user text hidden; 2/3-col grids → 1 col; search flexes |
| **≤ 680px** | Reduced page padding, KPIs → 1 col, kanban → 1 col, forms → 1 col, breadcrumb hidden, size grid → 3 cols |

Verified: zero horizontal overflow on all 16 screens at 1366×768; all 15 nav items fit
without scrolling from 768px viewport height upward.

## D6. Accessibility
- Visible `:focus-visible` outlines on every interactive element
- `Ctrl/Cmd + K` search shortcut, `Escape` to close modals
- `aria-label` on icon-only buttons; `title` tooltips on collapsed nav
- Full `@media (prefers-reduced-motion: reduce)` block disabling all animation
- **Colour is never the only signal** — every status carries text alongside its colour
- Accent-tinted `::selection`; slim custom scrollbars in both themes

---

# PART E — SCOPE STATUS

## E1. Fully working in the demo
- All 16 screens, hash routing, deep links, breadcrumbs, fallback route
- **Material Planning calculator** — real BOM maths, live recalculation, 5 passing assertions
- 15 data tables in total; the 7 main registers (Orders, Stock, PO, Vendors, Job Work,
  Dispatch, Payments) carry live free-text search + status chip filtering
- Sidebar collapse to icon rail, persisted · light/dark theme, persisted
- Interactive charts: 2 line charts, 2 bar charts, 2 donuts (hover + legend sync), 5 sparklines
- All 10 modal forms open, populate dropdowns from live data, confirm with toasts
- Every derived figure computed from the dataset — stock value, order value, shortfall
  counts, receivables, open PO counts, accessory totals
- Cross-linking: every order reference anywhere navigates to that order

## E2. Requires the backend phase
- Persistence — forms confirm but nothing survives a refresh
- Real authentication, and enforcement of the role permissions shown on Settings
- Actual PDF generation (invoice, packing list, e-way bill) and GST / e-invoice APIs
- Email / WhatsApp to buyers and suppliers; file and tech-pack uploads
- Barcode / QR on cartons and challans; bank reconciliation feeds
- Audit log of who changed what, when
- Multi-user concurrency, real reorder automation, actual capacity planning

## E3. Deliberate demo simplifications
- 8 orders shown while KPIs say 18 — dataset is a representative sample, labelled as such
- Legacy dollar-scale figures converted at a fixed FX of 83 rather than a live rate
- Charts are static SVG, not zoomable/pannable
- Filter chips match on row text rather than on typed fields
- Search is client-side across visible rows only

---

*Specification reflects the demo as built. Everything here is open to change — this is a
visual and functional proposal, not a frozen requirement document.*
