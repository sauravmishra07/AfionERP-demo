# Afion International — Apparel Export ERP
### Demo Walkthrough & Page-wise Feature Guide

This document explains what the demo contains, screen by screen: which page is responsible
for which part of the business, what data it shows, and what each button does.

**File:** `index.html` — a single self-contained file (HTML + CSS + JS inlined).
No server, no internet and no installation needed. Double-click to open in any modern browser.

**Navigation:** the demo is a single-page app driven by the URL hash, so any screen can be
opened directly or bookmarked — e.g. `index.html#orders`, `index.html#jobwork`,
`index.html#order:AFI-1042`.

---

## 1. The business flow this software models

The whole system follows the real order lifecycle of a bulk apparel exporter. Each stage in
this chain is owned by one page (named in brackets):

```
Buyer enquiry
   ↓
Sampling — 3 to 4 samples per style, revised until approved   [Sample Development]
   ↓  (only an APPROVED sample can become an order)
Order confirmed — style no, sizes, brand, qty, fabric, FOB     [Orders]
   ↓
Material check against godown stock                            [Stock & Inventory]
   ↓  BOM explosion: per-piece standard × order qty + wastage   [Material Planning]
   ↓  shortfall → purchase order → goods received → stock up    [Purchase Orders]
   ↓  buttons, labels, tags, laces checked per order            [Accessories]
   ↓
Outsourced processes — printing, dyeing, softing, cutting,
stitching, finishing. Issued on challan, tracked until it
physically returns to the factory                              [Vendors + Job Work]
   ↓
In-house production — cutting → stitching → finishing          [Production Floor]
   ↓
Packing — cartons, poly bags, tape checked before packing       [Packing & Cartons]
   ↓
Dispatch — invoice, packing list, e-way bill, challan, BL.
Exported By Air or By Sea                                      [Dispatch & Documents]
   ↓
Payment received — Letter of Credit (LC) or T/T                 [Payments]
   ↓
Order closed
```

Two things deliberately run *across* every stage:

- **Every record is linked to an Order ID.** Stock reservations, POs, job work challans,
  cartons, invoices and payments all carry the order number, so the admin can always ask
  "what is the position of AFI-1042?" and get one answer.
- **Material lying outside the factory is never lost from view.** Job work challans show
  issued vs received quantity per order per vendor.

---

## 2. Global shell — present on every page

| Element | Behaviour |
|---|---|
| **Sidebar** | 15 modules in 5 groups: Merchandising, Materials, Production, Export & Finance, System. Live count badges (6 samples, 18 orders, 4 POs, 2 accessories in red). |
| **Collapse toggle** | Panel icon in the top bar shrinks the sidebar to a 78px **icon-only rail** — labels, badges and brand name hide, icons centre, tooltips appear on hover. The red alert dot survives collapse. Choice is remembered between visits. |
| **Breadcrumb** | Auto-updates to `Group / Page / Record`, e.g. `Merchandising / Orders / AFI-1042`. |
| **Live chip** | `● Unit 1 · Noida · Live` with a breathing dot — pulls in factory status. |
| **Global search** | Search box with `Ctrl + K` shortcut, placeholder covers style no, order, vendor and PO. |
| **Alerts bell** | Notification count (5). |
| **Theme toggle** | Full light ⇄ dark mode. Every colour, chart and shadow is theme-aware. Choice is remembered. |
| **User block** | Signed-in user with role — `Saurav Mishra · Merchandising Head`. |
| **Mobile** | Below 980px the sidebar becomes a slide-in drawer with a hamburger; grids collapse to single column. |

**Interaction feedback used throughout:** slide-in toast confirmations for every save,
hover lift on cards and buttons, orange row markers on table hover, page content that
fades and rises in on navigation.

---

## 3. Page-by-page features

### 3.1 Dashboard — `#dashboard`
**Purpose:** one screen for the owner/merchandising head to see the entire factory position.

- **Hero banner** — greeting plus 5 headline figures: Live Orders (18, +3), Pieces in WIP,
  Shipments Due this month, On-Time Delivery 94.2%, Unit 1 Capacity 78%.
  Quick actions: Export, New Sample, Create Order.
- **4 KPI cards** with trend chips and sparklines — Live Order Value (₹), Pieces in
  Production, Material Shortfall (count of items blocking orders), Payment Receivable.
- **Order Pipeline stepper** — Sampling → Order Confirmed → Material → Job Work →
  Production → Packing → Dispatch, each with a live count (2 pending, 7 out, 4 running).
  The current stage pulses.
- **Dispatch trend line chart** — this season vs last season monthly dispatched pieces,
  with projected months marked.
- **Production Split donut** — open pieces by stage. Hovering a slice (or a legend row)
  highlights it and the centre switches to that stage's figure, e.g. `24,000 / CUTTING — 25%`.
  Legend rows show share % with mini bars.
- **"Needs Your Action" list** — 5 real blockers, each clicking through to the responsible page:
  fabric out of stock → Purchase Orders; hang tags short → Stock; overdue job work challan →
  Job Work; sample awaiting buyer comments → Samples; invoice draft pending → Dispatch.
- **Live Orders table** — 6 open orders with buyer, qty, stage, progress bar and ship date.
  Any row opens the full order.

### 3.2 Sample Development — `#samples`
**Purpose:** the pre-order stage — 3–4 samples per style, revised until the buyer approves.
**An order can only be created from an approved sample.**

- KPIs: Active Sample Styles, Awaiting Buyer Comments, Approved → Order Ready,
  Avg Rounds per Style (2.4 against a target of ≤ 2.0).
- **One card per style** with a fabric/colour swatch, style no, buyer, description and status
  (In Sampling / Client Review / Revision / Approved / Rejected).
- **Round-by-round timeline inside each card** — Proto → Fit → Size Set → PP, showing what
  was sent when and what the buyer said. This is the "send → comments → change → resend"
  loop, visible as history.
- Actions per card: **Log Comment**, **New Round** (revision), and for approved styles a
  gold **Convert to Order** button that opens the order form pre-filled.
- **New Sample Request** form: buyer, style no, description, sample type, no. of pieces,
  target date, fabric, colourways, tech-pack notes.

### 3.3 Orders — `#orders`
**Purpose:** the register of all confirmed buyer orders.

- KPIs: Total Orders, Order Quantity (pcs), Order Value (FOB, ₹), Shipments This Month.
- **Full order table** — Order/Style, Buyer + description with brand avatar, fabric type,
  order qty, cut qty, stage, progress bar, ship-by date with priority, value, payment terms
  (LC / T-T) and shipment mode (Air / Sea).
- **Filter chips by stage** — Material Pending, Cutting, Stitching, Finishing, Packing,
  Dispatched, Closed — plus free-text search across order, style and buyer.
- **Create Order** form captures everything the brief asked for: approved sample, style no,
  buyer PO no, order quantity, fabric type, FOB price/pc, ship date, payment terms,
  shipment mode, priority, **size breakdown % across S–3XL**, and special instructions.

### 3.4 Order Detail — `#order:AFI-1042`
**Purpose:** the single source of truth for one order. Reached by clicking any order row
anywhere in the system. *(Not a sidebar item — it is a drill-down.)*

- **9-stage lifecycle stepper** — Order Confirmed → Material Sourcing → Job Work → Cutting →
  Stitching → Finishing → Packing → Dispatch → Payment, with completed/in-progress/pending state.
- KPIs: Order Quantity (with pcs cut), FOB Value, Ship Date with priority, Completion %.
- **Bill of Material table** — per-piece standard, wastage %, total required for this order
  quantity, free stock and an Available/Shortfall flag per material. This is the
  "one piece needs this much raw material" calculation the brief described.
- **Size breakdown** — S/M/L/XL/2XL/3XL as bars with the actual piece count per size.
- **Order Activity timeline** — the real audit trail: sample approved → fabric PO raised →
  fabric received and inspected (4-point system) → dyeing job work sent and received →
  cutting done → stitching in progress → finishing/packing/dispatch pending.
- Actions: Send Job Work, Create Invoice.

### 3.5 Stock & Inventory — `#stock`
**Purpose:** the godown. Everything in stock, what's reserved, what must be reordered.

- KPIs: Stock Value (₹, with sparkline), Below Reorder/Out count, Open Purchase Orders,
  Reserved for Orders %.
- **Alert banner** naming the actual blockers, with a one-click **Generate 3 POs** button.
- **Material Master table** — code, material, category (Fabric / Accessory / Packing),
  in stock, reserved, **free** (negative shown in red), reorder level, status
  (Healthy / Below Reorder / Short for Orders / Out of Stock), rate, godown location, supplier.
- Filter chips by category; search by material or code.
- Per-row quick actions: add stock, raise PO.
- Actions: **Receive (GRN)**, **Raise PO**, **Add Stock**.
  The Add Stock form links the entry to a PO so receipts and stock stay in sync.

### 3.6 Material Planning — `#planning`
**Purpose:** the calculator the brief asked for — *"they already calculated the one pc
required this much raw material, then this is calculated on dashboard if user enters how
much quantity is going to be created."*
**This is the one page with live working logic in the demo.**

- Pick a **style**, type an **order quantity**, optionally plan against an existing order.
- The system instantly explodes the bill of material and recalculates as you type:
  - `Required = per-piece standard × quantity × (1 + wastage %)`
  - `Free stock = in stock − reserved`
  - `Shortfall = Required − Free stock` (never negative)
  - `Buy cost = shortfall × rate`
- Output table per material line: per pc, wastage, required, free stock, shortfall,
  buy cost and In Stock/Purchase status, with **total estimated procurement cost** in the footer.
- If anything is short, a gold **Raise N PO** button appears; if not, an
  "All material available" badge shows instead.

### 3.7 Purchase Orders — `#po`
**Purpose:** procurement of material that isn't in stock, tracked until received.

- KPIs: Open POs, Open PO Value (₹), Arriving in 7 Days, On-Time Supply %.
- **PO table** — PO no, material, supplier, quantity, **linked order** (clickable),
  value, PO date, ETA, **received % progress bar**, status
  (Ordered / In Transit / Partially Received / Received).
- Filter chips by status; search by PO, material or supplier.
- **GRN (Goods Receipt)** button per pending PO — receiving updates stock and releases the
  linked order, which is the loop the brief described ("if ordered raw material is received
  in stocks then stock updated").
- Forms: **New Purchase Order** (supplier, against order, material, qty, rate, expected
  delivery, payment terms, delivery location, specs) and **Goods Receipt**.

### 3.8 Accessories — `#accessory`
**Purpose:** buttons, labels, tags, laces, zips, thread — managed as stock but viewed
per order, because a shortage of ₹2 tags can hold a ₹1.5 Cr shipment.

- KPIs: Accessory SKUs, Short for Orders, Accessory Stock Value, Avg Lead Time.
- **Accessory Stock table** — free qty (red when negative), reserved, status, quick reorder.
- **Requirement by Order table** — the accessory spec per order in plain words
  (e.g. *"12 buttons + 1 label + 1 tag + poly bag per pc"*) with
  Available / Shortfall / Not Ordered status.

### 3.9 Vendors — `#vendors`
**Purpose:** the master list of outsourcing partners, grouped by process — exactly the
"pages to manage the vendors list all vendor category" requirement.

- KPIs: Active Vendors, Open Job Work, Avg On-Time %, Job Work Payable (₹).
- **Vendor Master table** — vendor with avatar and GSTIN, **process category**
  (Dyeing / Printing / Softing / Embroidery / Cutting / Stitching / Finishing / Washing),
  location, rate, capacity, active jobs, on-time performance bar, star rating.
- Filter chips for every process category.
- **Send** action per vendor opens the job work challan form.
- **Add Vendor** form and **Rate Card** export.

### 3.10 Job Work / Outsourcing — `#jobwork`
**Purpose:** track material that has physically left the factory for an outside process
and must come back. The core of the outsourcing requirement.

- KPIs: Material Outside (units, across 4 vendors), Received Back %, Overdue Challans,
  Avg Turnaround days vs target.
- **Job Work Register** — challan no, **linked order**, vendor, process, material issued,
  sent qty, received qty, completion bar, out/due dates, status
  (In Process / Received / Overdue).
- Filter chips by status; search by challan, vendor or process.
- **Receive** action per open challan posts the inward entry that adds processed material
  back to stock against the same order.
- **Explainer note** on the page describing the GST-compliant non-sale challan flow —
  useful when demoing to the client.

### 3.11 Production Floor — `#production`
**Purpose:** the in-house manufacturing stages — cutting, stitching, finishing, packing.

- KPIs: Today's Output (pcs vs target, with sparkline), **DHU quality** (defects per 100
  units), Manpower Present (412/448), Lines Idle with reason.
- **Kanban board** with 4 columns — Cutting, Stitching, Finishing, Packing. Each card shows
  order id, buyer, product, progress bar, pieces done vs total, the assigned team, and an
  On track / Blocked flag. Cards click through to the order. A blocked card shows *why*
  (e.g. AFI-1037 blocked — material).
- **Line-wise production table** — line, order, operation, planned vs actual output,
  efficiency bar, supervisor, status. Idle lines show the reason (awaiting fabric, changeover).
- **Log Production** form: daily output entry per line and operation.

### 3.12 Packing & Cartons — `#packing`
**Purpose:** the packing-material stock check the brief specifically asked for —
*"in packaging they should also check for stock that they have boxes, containers and
other things required."*

- KPIs: Cartons In Stock (with reserved), Packing Shortfall, Cartons To Build, Packed Today.
- **Packing Material Check table** — export cartons, poly bags, BOPP tape, silica gel,
  corner protectors, shipping mark stickers: in stock vs required vs **balance**, with
  Sufficient / Reorder Now status. Negative balance is red.
- **Carton Plan by Order table** — pack ratio (solid colour, ratio pack 1-2-2-1…),
  pieces per carton, total cartons, status.
- Actions: Order Packing Material, Generate Packing List.

### 3.13 Dispatch & Export Documents — `#dispatch`
**Purpose:** invoice/e-way bill/challan generation and the Air-vs-Sea export step.

- KPIs: Shipments FY (19 sea · 5 air), **By Air %**, **By Sea %**, Docs Pending.
- **Export Invoices table** — invoice no, order/buyer, **mode (Air/Sea)**, route
  (e.g. Nhava Sheva → Antwerp), cartons, gross weight, invoice value, date,
  **document chips** (Invoice, Packing List, E-Way Bill, BL, COO) and status.
- Filter chips: Air, Sea, Docs In Progress, Delivered.
- **Document Checklist** panel for the active shipment — Commercial Invoice, Packing List,
  E-Way Bill, Airway Bill, Certificate of Origin, GSP/Form A — each either
  "Generated · ready to send" or with a **Generate** button.
- **Shipment Tracking timeline** — factory stuffing with container seal → customs clearance
  with shipping bill no → shipped on board with BL no → in transit → delivered.
- **Create Export Invoice** form generates invoice, packing list and e-way bill together.

### 3.14 Payments (LC / T-T) — `#payments`
**Purpose:** international receipts — the two methods the brief named:
**Letter of Credit** and **T/T**.

- KPIs: Received FY (₹, with sparkline), Outstanding, LC Under Negotiation,
  **Avg Realisation Days** (LC 58 vs T/T 22 — a genuinely useful export metric).
- **Receivables table** — order/buyer, invoice value, **method (LC / T-T)**, bank and terms
  (e.g. *HSBC · LC 90 days*), LC/reference number, due date, **received % bar**, status
  (Awaited / Partial / Received).
- Filter chips: LC, T/T, Awaited, Partial, Received.
- **Record Receipt** per open invoice; receipt voucher print for settled ones.
- **Receipts by Method chart** — LC vs T/T vs Advance vs Pending.
- **LC Milestones timeline** — LC received and checked → amendment (extended shipment date)
  → goods shipped and docs prepared → documents negotiated at bank → payment credited.
  This is where an export house actually loses money, so it gets its own view.

### 3.15 Reports & Analytics — `#reports`
**Purpose:** management reporting across order, production, material and finance.

- KPIs: On-Time Delivery, Capacity Utilised, Fabric Wastage vs target, Gross Margin.
- **Dispatch & Payment Realisation trend** — line chart of pieces shipped against value
  realised, with Monthly/Quarterly toggle.
- **Buyer-wise Order Value** bar chart (₹ per buyer).
- **Process Cost Split donut** — outsourced job work spend by process, interactive, with
  ₹ values in the centre and share % in the legend.
- **Standard Reports register**, each runnable: Order Status Summary (daily),
  Material Consumption vs Standard (per order), Job Work Pending Register (weekly),
  Production Efficiency & DHU (daily), Stock Ageing & Reorder (monthly),
  Export Realisation LC/T-T (monthly), Buyer Profitability (per order).

### 3.16 Users & Settings — `#settings`
**Purpose:** role-based access and the company details printed on every document.

- **Team & Roles table** — user with avatar and email, role, permitted modules, status.
  Roles shown: Merchandising Head, Store Manager, Production Manager, Accounts, Admin,
  Sampling Incharge (invited). This demonstrates that each team member sees only their modules.
- **Company & Export Setup form** — legal name, **IEC code**, **GSTIN**, invoicing currency,
  default port (Nhava Sheva / Mundra / Delhi Air Cargo), financial year, registered address.
  Used on all generated invoices and documents.
- Invite User action.

---

## 4. Data-entry forms (modals)

Ten forms are wired across the pages. Each opens over a dimmed backdrop, closes on
Escape or Cancel, and confirms with a toast.

| Form | Opened from | Captures |
|---|---|---|
| New Sample Request | Samples, Dashboard | Buyer, style, description, sample type, pieces, target date, fabric, colourways, notes |
| Create Order | Orders, Samples (approved), Dashboard | Approved sample, style, buyer PO, qty, fabric, FOB/pc, ship date, payment terms, mode, priority, size % breakdown |
| Add / Adjust Stock | Stock, Accessories | Category, material, qty, UOM, rate, godown, supplier, against PO, remarks |
| Raise Purchase Order | Stock, Planning, PO, Accessories, Packing | Supplier, against order, material, qty, rate, delivery date, payment terms, delivery point, specs |
| Goods Receipt (GRN) | Stock, PO, Job Work | Receipt against a PO **or** a job work challan |
| New Job Work Challan | Vendors, Job Work, Order Detail | Vendor, process, order, material, qty issued, expected return |
| Log Production | Production Floor | Line, operation, order, output qty, date |
| Add Vendor | Vendors | Name, process category, location, rate, capacity |
| Create Export Invoice | Dispatch, Order Detail | Invoice value, cartons, weight, route, mode — generates invoice + packing list + e-way bill |
| Record Payment Receipt | Payments | Invoice, method (LC/T-T), amount received, bank reference |

---

## 5. What is live vs what needs the backend

Being clear about this avoids awkward questions during the demo.

**Genuinely working in the demo**
- All 16 screens, full navigation, breadcrumbs, deep links
- **Material Planning calculator** — real BOM explosion maths, recalculates as you type
- Table search and status-chip filtering on every register
- Sidebar collapse to icon rail, light/dark theme — both remembered between visits
- Interactive charts (line, bar, donut with hover readouts)
- All forms open, validate visually and confirm; modals, toasts, responsive layouts
- Derived figures — stock value, order value, shortfall counts and receivables are all
  computed from the demo dataset, not typed in

**Needs the backend build (next phase)**
- Persisting anything — forms confirm but don't save after a refresh
- Real login, and enforcing the role permissions shown on the Settings page
- Actual document PDFs (invoice, packing list, e-way bill), GST/e-invoice APIs
- Email/WhatsApp to buyers and suppliers, file and tech-pack uploads
- Barcode/QR for cartons and challans, bank reconciliation feeds
- Audit log of who changed what

**Demo data:** 8 orders, 6 sample styles, 6 vendors, 6 job work challans, 6 POs, 4 shipments,
4 payments, a full material master and per-style bills of material — sized to look like a
real working month.

---

## 6. Design system

- **Palette** (Star Admin 2 Pro): primary orange `#F29F67` and charcoal `#1E1E2C`;
  supporting blue `#3B8FF3`, teal `#34B1AA`, gold `#E0B50F`. Warm Athens-grey `#F6F4F1`
  background. Full dark theme with `#1E1E2C` surfaces.
- **Currency:** Indian formatting throughout — ₹ with lakh/crore grouping (₹9.89 Cr, ₹79.68 L).
- **Typography:** Inter / Segoe UI, with a monospaced face for codes and reference numbers.
- **Components:** KPI cards with tone-coded glow, status pills, progress bars, steppers,
  timelines, kanban cards, sample swatch cards, data tables with sticky headers,
  modals, toasts, notes/alert banners.
- **Accessibility:** keyboard focus rings, `Ctrl+K` search, honours
  `prefers-reduced-motion`, and colour is never the only signal — every status also carries text.
- **Zero dependencies.** No frameworks, no CDN, no fonts fetched, no build step. All charts
  are hand-drawn SVG, so the file opens offline and loads instantly.

---

*Demo prepared for client review. Layout, workflow and terminology are all open to change —
this is the conversation starter, not the final specification.*
