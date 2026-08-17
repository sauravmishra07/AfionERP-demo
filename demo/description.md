# Afion International — Apparel Export ERP
### Demo Guide (Hinglish) — kaun page kya kaam karta hai

Ye document batata hai ki demo me kya kya hai — screen by screen. Kaunsa page business ke
kaunse part ko handle karta hai, usme kaunsa data dikhta hai, aur har button kya karta hai.

**File:** `index.html` — ek hi single file hai (HTML + CSS + JS sab andar hi inline hai).
Koi server nahi, koi installation nahi. Bas double-click karo, kisi bhi browser me khul jayega.

**Navigation:** ye single-page app hai jo URL hash pe chalta hai, isliye koi bhi screen
direct khol sakte ho ya bookmark kar sakte ho — jaise `index.html#orders`,
`index.html#jobwork`, `index.html#order:AFI-1042`.

> **Note:** fonts (Outfit + Roboto Slab) Google se aate hain, isliye pehli baar internet
> chahiye. Internet na ho to bhi page chalega, bas font local fallback pe chala jayega.

---

## 1. Business flow jo ye software follow karta hai

Pura system ek real bulk apparel exporter ke order lifecycle pe bana hai. Neeche har stage
ke saamne bracket me uska owner page likha hai:

```
Buyer enquiry
   ↓
Sampling — ek style ke 3-4 sample, jab tak approve na ho tab tak revision   [Sample Development]
   ↓  (sirf APPROVED sample hi order ban sakta hai)
Order confirm — style no, sizes, brand, qty, fabric, FOB rate               [Orders]
   ↓
Stock check — godown me material hai ya nahi                               [Stock & Inventory]
   ↓  BOM calculation: per piece standard × order qty + wastage             [Material Planning]
   ↓  material kam pade to PO → goods receive → stock update                [Purchase Orders]
   ↓  button, label, tag, lace har order ke hisaab se check                 [Accessories]
   ↓
Outsource work — printing, dyeing, softing, cutting, stitching, finishing.
Challan pe material bahar jaata hai aur wapas aane tak track hota hai      [Vendors + Job Work]
   ↓
In-house production — cutting → stitching → finishing                      [Production Floor]
   ↓
Packing — carton, poly bag, tape ka stock pehle check hota hai              [Packing & Cartons]
   ↓
Dispatch — invoice, packing list, e-way bill, challan, BL banta hai.
Export By Air ya By Sea                                                    [Dispatch & Documents]
   ↓
Payment aata hai — Letter of Credit (LC) ya T/T                            [Payments]
   ↓
Order close
```

Do cheezein jaan-boojh kar **har stage me** rakhi gayi hain:

- **Har record ek Order ID se juda hua hai.** Stock reservation, PO, job work challan,
  carton, invoice aur payment — sab pe order number rehta hai. Isliye admin kabhi bhi puch
  sakta hai "AFI-1042 ki position kya hai?" aur ek hi jagah pura jawab mil jata hai.
- **Factory ke bahar pada material kabhi nazar se nahi hatta.** Job work challan me har
  order, har vendor ka issued vs received quantity dikhta rehta hai.

---

## 2. Global shell — ye har page pe rehta hai

| Cheez | Kaam |
|---|---|
| **Sidebar** | 15 module, 5 group me: Merchandising, Materials, Production, Export & Finance, System. Live count badge (6 sample, 18 order, 4 PO, 2 accessory laal rang me). |
| **Collapse toggle** | Top bar me panel icon dabao — sidebar sikud kar **sirf icon wala 78px rail** ban jata hai. Label, badge, brand name hide, icon center me, hover pe tooltip. Laal alert dot collapse me bhi dikhta rehta hai. Setting yaad rehti hai. |
| **Breadcrumb** | Apne aap update hota hai — `Group / Page / Record`, jaise `Merchandising / Orders / AFI-1042`. |
| **Live chip** | `● Unit 1 · Noida · Live` — blink karta dot, factory live status. |
| **Global search** | Search box, `Ctrl + K` shortcut. Style no, order, vendor, PO sab dhoondh sakte ho. |
| **Alerts bell** | Notification count (5). |
| **Theme toggle** | Pura light ⇄ dark mode. Har colour, chart, shadow dono theme me sahi dikhta hai. Setting yaad rehti hai. |
| **User block** | Logged-in user aur uska role — `Saurav Mishra · Merchandising Head`. |
| **Mobile** | 980px se chhote screen pe sidebar drawer ban jata hai (hamburger se khulta hai), grid single column ho jate hain. |

**Feedback jo pure system me use hua hai:** har save pe slide-in toast confirmation, card aur
button pe hover lift, table row pe orange marker, page badalte waqt content ka fade-and-rise.

---

## 3. Page-wise features

### 3.1 Dashboard — `#dashboard`
**Kaam:** owner / merchandising head ko ek hi screen pe puri factory ki position dikhana.

- **Hero banner** — greeting ke saath 5 main figure: Live Orders (18, +3), Pieces in WIP,
  is mahine ke Shipments Due, On-Time Delivery 94.2%, Unit 1 Capacity 78%.
  Quick action: Export, New Sample, Create Order.
- **4 KPI card** — trend chip aur mini graph ke saath: Live Order Value (₹),
  Pieces in Production, Material Shortfall (kitne item order rok rahe hain),
  Payment Receivable.
- **Order Pipeline stepper** — Sampling → Order Confirmed → Material → Job Work →
  Production → Packing → Dispatch. Har stage pe live count (2 pending, 7 out, 4 running).
  Jo stage chal rahi hai wo blink karti hai.
- **Dispatch trend line chart** — is season vs pichhle season ka month-wise dispatched
  pieces, aage ke projected month bhi marked.
- **Production Split donut** — stage ke hisaab se open pieces. Kisi bhi slice pe (ya legend
  row pe) hover karo to wo highlight hoti hai aur beech ka number us stage ka ban jata hai,
  jaise `24,000 / CUTTING — 25%`. Legend me % share ke chhote bar bhi hain.
- **"Needs Your Action" list** — 5 asli blocker, har ek click karke sidha responsible page
  pe le jata hai: fabric out of stock → Purchase Orders; hang tag short → Stock;
  overdue job work challan → Job Work; sample pe buyer comment pending → Samples;
  invoice draft pending → Dispatch.
- **Live Orders table** — 6 open order, buyer, qty, stage, progress bar, ship date ke saath.
  Kisi bhi row pe click karo to pura order khul jata hai.

### 3.2 Sample Development — `#samples`
**Kaam:** order se pehle ka stage — ek style ke 3-4 sample, jab tak buyer approve na kare
tab tak revision. **Order sirf approved sample se hi ban sakta hai.**

- KPI: Active Sample Styles, Awaiting Buyer Comments, Approved → Order Ready,
  Avg Rounds per Style (abhi 2.4, target ≤ 2.0).
- **Har style ka apna card** — fabric/colour swatch, style no, buyer, description aur status
  (In Sampling / Client Review / Revision / Approved / Rejected).
- **Card ke andar round-by-round timeline** — Proto → Fit → Size Set → PP. Kab kya bheja gaya
  aur buyer ne kya bola, sab dikhta hai. Yahi wo "sample bheja → comments aaye → change kiya
  → dobara bheja" loop hai, poori history ke saath.
- Card ke action: **Log Comment**, **New Round** (revision), aur approved style pe gold
  **Convert to Order** button — jo order form pehle se bhara hua khol deta hai.
- **New Sample Request** form: buyer, style no, description, sample type, kitne piece,
  target date, fabric, colourways, tech-pack notes.

### 3.3 Orders — `#orders`
**Kaam:** sabhi confirm ho chuke buyer order ka register.

- KPI: Total Orders, Order Quantity (pcs), Order Value (FOB, ₹), Shipments This Month.
- **Pura order table** — Order/Style, Buyer + description (brand avatar ke saath), fabric
  type, order qty, cut qty, stage, progress bar, ship-by date + priority, value,
  payment terms (LC / T-T) aur shipment mode (Air / Sea).
- **Stage ke hisaab se filter chip** — Material Pending, Cutting, Stitching, Finishing,
  Packing, Dispatched, Closed. Saath me order, style, buyer pe free-text search.
- **Create Order** form me wo sab hai jo aapne bola tha: approved sample, style no,
  buyer PO no, order quantity, fabric type, FOB price/pc, ship date, payment terms,
  shipment mode, priority, **S se 3XL tak size breakdown %**, aur special instructions.

### 3.4 Order Detail — `#order:AFI-1042`
**Kaam:** ek order ki puri sacchai ek jagah. System me kahin bhi order row pe click karo,
yahi khulta hai. *(Ye sidebar me nahi hai — ye drill-down page hai.)*

- **9-stage lifecycle stepper** — Order Confirmed → Material Sourcing → Job Work → Cutting →
  Stitching → Finishing → Packing → Dispatch → Payment, completed/in-progress/pending ke saath.
- KPI: Order Quantity (kitne cut hue), FOB Value, Ship Date + priority, Completion %.
- **Bill of Material table** — per piece standard, wastage %, is order qty ke liye total
  required, free stock aur har material pe Available/Shortfall flag. Yahi wo
  "ek piece me itna raw material lagta hai" ka calculation hai jo aapne bola tha.
- **Size breakdown** — S/M/L/XL/2XL/3XL bar ke roop me, har size ka actual piece count.
- **Order Activity timeline** — asli audit trail: sample approve → fabric PO raise →
  fabric receive aur inspection (4-point system) → dyeing job work bheja aur wapas aaya →
  cutting complete → stitching chal rahi hai → finishing/packing/dispatch pending.
- Action: Send Job Work, Create Invoice.

### 3.5 Stock & Inventory — `#stock`
**Kaam:** godown. Kya stock me hai, kitna reserve hai, kya turant order karna hai.

- KPI: Stock Value (₹, mini graph ke saath), Below Reorder/Out count, Open Purchase Orders,
  Reserved for Orders %.
- **Alert banner** jisme naam le kar blocker likhe hain, aur ek click ka
  **Generate 3 POs** button.
- **Material Master table** — code, material, category (Fabric / Accessory / Packing),
  in stock, reserved, **free** (minus me ho to laal), reorder level, status
  (Healthy / Below Reorder / Short for Orders / Out of Stock), rate, godown location, supplier.
- Category ke filter chip; material ya code se search.
- Har row pe quick action: stock add karo, PO raise karo.
- Page action: **Receive (GRN)**, **Raise PO**, **Add Stock**.
  Add Stock form entry ko PO se jodta hai, isliye receipt aur stock dono sync me rehte hain.

### 3.6 Material Planning — `#planning`
**Kaam:** wahi calculator jo aapne bola tha — *"ek piece me itna raw material lagta hai,
user quantity daale to dashboard pe calculate ho jaye."*
**Demo me sirf isi page pe asli working logic hai.**

- **Style** select karo, **order quantity** type karo, chahe to existing order ke against plan karo.
- System turant BOM explode karta hai aur type karte-karte hi dobara calculate karta hai:
  - `Required = per piece standard × quantity × (1 + wastage %)`
  - `Free stock = in stock − reserved`
  - `Shortfall = Required − Free stock` (minus me kabhi nahi jayega)
  - `Buy cost = shortfall × rate`
- Output table me har material line pe: per pc, wastage, required, free stock, shortfall,
  buy cost aur In Stock/Purchase status. Footer me **total estimated procurement cost**.
- Kuch bhi kam pade to gold **Raise N PO** button aa jata hai; sab available ho to
  "All material available" badge dikhta hai.

### 3.7 Purchase Orders — `#po`
**Kaam:** jo material stock me nahi hai uski purchase, receive hone tak track.

- KPI: Open POs, Open PO Value (₹), Arriving in 7 Days, On-Time Supply %.
- **PO table** — PO no, material, supplier, quantity, **linked order** (clickable),
  value, PO date, ETA, **received % progress bar**, status
  (Ordered / In Transit / Partially Received / Received).
- Status ke filter chip; PO, material ya supplier se search.
- Pending PO pe **GRN (Goods Receipt)** button — receive karte hi stock update hota hai aur
  linked order release ho jata hai. Yahi wo loop hai jo aapne bola tha ("order kiya hua raw
  material aa jaye to stock update ho jaye").
- Form: **New Purchase Order** (supplier, against order, material, qty, rate, expected
  delivery, payment terms, delivery point, specification) aur **Goods Receipt**.

### 3.8 Accessories — `#accessory`
**Kaam:** button, label, tag, lace, zip, thread — stock ki tarah manage hote hain lekin
order ke hisaab se dikhte hain, kyunki ₹2 ke tag ki kami ₹1.5 Cr ki shipment rok sakti hai.

- KPI: Accessory SKUs, Short for Orders, Accessory Stock Value, Avg Lead Time.
- **Accessory Stock table** — free qty (minus me laal), reserved, status, quick reorder.
- **Requirement by Order table** — har order ka accessory spec seedhi bhasha me
  (jaise *"12 button + 1 label + 1 tag + poly bag per pc"*) aur
  Available / Shortfall / Not Ordered status.

### 3.9 Vendors — `#vendors`
**Kaam:** outsourcing partner ki master list, process ke hisaab se — bilkul wahi
"vendor list aur vendor category manage karne ka page" jo aapne bola tha.

- KPI: Active Vendors, Open Job Work, Avg On-Time %, Job Work Payable (₹).
- **Vendor Master table** — vendor (avatar + GSTIN ke saath), **process category**
  (Dyeing / Printing / Softing / Embroidery / Cutting / Stitching / Finishing / Washing),
  location, rate, capacity, active jobs, on-time performance bar, star rating.
- Har process category ka filter chip.
- Vendor ke saamne **Send** button job work challan form khol deta hai.
- **Add Vendor** form aur **Rate Card** export.

### 3.10 Job Work / Outsourcing — `#jobwork`
**Kaam:** jo material factory se bahar chala gaya hai aur wapas aana hai, use track karna.
Outsourcing requirement ka sabse important page.

- KPI: Material Outside (units, 4 vendor ke paas), Received Back %, Overdue Challans,
  Avg Turnaround din vs target.
- **Job Work Register** — challan no, **linked order**, vendor, process, material issued,
  sent qty, received qty, completion bar, out/due date, status
  (In Process / Received / Overdue).
- Status ke filter chip; challan, vendor ya process se search.
- Open challan pe **Receive** button — inward entry post karta hai jo processed material ko
  usi order ke against stock me wapas jod deta hai.
- Page pe ek **explainer note** bhi hai jo GST-compliant non-sale challan flow samjhata hai —
  client ko demo dete waqt kaam aayega.

### 3.11 Production Floor — `#production`
**Kaam:** apni factory ke andar ka kaam — cutting, stitching, finishing, packing.

- KPI: Today's Output (pcs vs target, mini graph ke saath), **DHU quality**
  (100 unit me kitne defect), Manpower Present (412/448), Lines Idle + reason.
- **Kanban board**, 4 column — Cutting, Stitching, Finishing, Packing. Har card pe order id,
  buyer, product, progress bar, kitne piece ho gaye vs total, team, aur
  On track / Blocked flag. Card click karo to order khulta hai. Blocked card *reason* bhi
  batata hai (jaise AFI-1037 blocked — material).
- **Line-wise production table** — line, order, operation, planned vs actual output,
  efficiency bar, supervisor, status. Idle line pe reason likha hai
  (fabric ka intezaar, changeover).
- **Log Production** form: line aur operation ke hisaab se daily output entry.

### 3.12 Packing & Cartons — `#packing`
**Kaam:** packing material ka wahi stock check jo aapne khaas kar ke bola tha —
*"packing me ye bhi check karna hai ki box, container aur baaki cheezein hain ya nahi."*

- KPI: Cartons In Stock (reserved ke saath), Packing Shortfall, Cartons To Build, Packed Today.
- **Packing Material Check table** — export carton, poly bag, BOPP tape, silica gel,
  corner protector, shipping mark sticker: in stock vs required vs **balance**, aur
  Sufficient / Reorder Now status. Balance minus me ho to laal.
- **Carton Plan by Order table** — pack ratio (solid colour, ratio pack 1-2-2-1…),
  ek carton me kitne piece, total carton, status.
- Action: Order Packing Material, Packing List generate.

### 3.13 Dispatch & Export Documents — `#dispatch`
**Kaam:** invoice / e-way bill / challan banana, aur Air ya Sea se export ka step.

- KPI: Shipments FY (19 sea · 5 air), **By Air %**, **By Sea %**, Docs Pending.
- **Export Invoices table** — invoice no, order/buyer, **mode (Air/Sea)**, route
  (jaise Nhava Sheva → Antwerp), carton, gross weight, invoice value, date,
  **document chip** (Invoice, Packing List, E-Way Bill, BL, COO) aur status.
- Filter chip: Air, Sea, Docs In Progress, Delivered.
- **Document Checklist** panel active shipment ke liye — Commercial Invoice, Packing List,
  E-Way Bill, Airway Bill, Certificate of Origin, GSP/Form A. Har ek ya to
  "Generated · ready to send" hai ya uske saamne **Generate** button hai.
- **Shipment Tracking timeline** — factory stuffing (container seal ke saath) →
  customs clearance (shipping bill no) → shipped on board (BL no) → in transit → delivered.
- **Create Export Invoice** form ek saath invoice, packing list aur e-way bill banata hai.

### 3.14 Payments (LC / T-T) — `#payments`
**Kaam:** international payment — wahi do method jo aapne bataye the:
**Letter of Credit** aur **T/T**.

- KPI: Received FY (₹, mini graph), Outstanding, LC Under Negotiation,
  **Avg Realisation Days** (LC 58 vs T/T 22 — export me ye bahut kaam ka number hai).
- **Receivables table** — order/buyer, invoice value, **method (LC / T-T)**,
  bank aur terms (jaise *HSBC · LC 90 days*), LC/reference number, due date,
  **received % bar**, status (Awaited / Partial / Received).
- Filter chip: LC, T/T, Awaited, Partial, Received.
- Open invoice pe **Record Receipt**; settle ho chuki invoice pe receipt voucher print.
- **Receipts by Method chart** — LC vs T/T vs Advance vs Pending.
- **LC Milestones timeline** — LC aaya aur check hua → amendment (shipment date extend) →
  goods ship hue aur docs bane → bank me documents negotiate hue → payment credit hua.
  Export house ka paisa asal me yahin phansta hai, isliye iska alag view diya hai.

### 3.15 Reports & Analytics — `#reports`
**Kaam:** order, production, material aur finance — sab ka management reporting.

- KPI: On-Time Delivery, Capacity Utilised, Fabric Wastage vs target, Gross Margin.
- **Dispatch & Payment Realisation trend** — line chart: kitne piece ship hue vs kitna value
  realise hua, Monthly/Quarterly toggle ke saath.
- **Buyer-wise Order Value** bar chart (har buyer ka ₹).
- **Process Cost Split donut** — outsource job work ka kharcha process ke hisaab se,
  interactive, beech me ₹ value aur legend me share %.
- **Standard Reports register**, har ek run ho sakti hai: Order Status Summary (daily),
  Material Consumption vs Standard (per order), Job Work Pending Register (weekly),
  Production Efficiency & DHU (daily), Stock Ageing & Reorder (monthly),
  Export Realisation LC/T-T (monthly), Buyer Profitability (per order).

### 3.16 Users & Settings — `#settings`
**Kaam:** role ke hisaab se access, aur company details jo har document pe print hoti hain.

- **Team & Roles table** — user (avatar + email), role, kaunse module de rakhe hain, status.
  Role dikhaye gaye hain: Merchandising Head, Store Manager, Production Manager, Accounts,
  Admin, Sampling Incharge (invited). Isse ye dikhta hai ki har banda sirf apna module dekhega.
- **Company & Export Setup form** — legal name, **IEC code**, **GSTIN**, invoicing currency,
  default port (Nhava Sheva / Mundra / Delhi Air Cargo), financial year, registered address.
  Ye sab generate hone wale invoice aur document pe use hota hai.
- Invite User action.

---

## 4. Data entry form (modal)

Pure system me 10 form lage hue hain. Har form dhundhle background pe khulta hai,
Escape ya Cancel se band hota hai, aur save pe toast confirmation deta hai.

| Form | Kahan se khulta hai | Kya bharna hai |
|---|---|---|
| New Sample Request | Samples, Dashboard | Buyer, style, description, sample type, piece, target date, fabric, colourways, notes |
| Create Order | Orders, Samples (approved), Dashboard | Approved sample, style, buyer PO, qty, fabric, FOB/pc, ship date, payment terms, mode, priority, size % breakdown |
| Add / Adjust Stock | Stock, Accessories | Category, material, qty, UOM, rate, godown, supplier, against PO, remarks |
| Raise Purchase Order | Stock, Planning, PO, Accessories, Packing | Supplier, against order, material, qty, rate, delivery date, payment terms, delivery point, spec |
| Goods Receipt (GRN) | Stock, PO, Job Work | PO ke against **ya** job work challan ke against receipt |
| New Job Work Challan | Vendors, Job Work, Order Detail | Vendor, process, order, material, issued qty, expected return |
| Log Production | Production Floor | Line, operation, order, output qty, date |
| Add Vendor | Vendors | Naam, process category, location, rate, capacity |
| Create Export Invoice | Dispatch, Order Detail | Invoice value, carton, weight, route, mode — invoice + packing list + e-way bill ek saath banata hai |
| Record Payment Receipt | Payments | Invoice, method (LC/T-T), amount received, bank reference |

---

## 5. Demo me kya chal raha hai vs kya backend me banega

Ye clear rakhna zaroori hai, warna demo dete waqt awkward sawal aa jate hain.

**Jo demo me sach me kaam kar raha hai**
- Sabhi 16 screen, poora navigation, breadcrumb, direct link
- **Material Planning calculator** — asli BOM calculation, type karte hi update hota hai
- Har register me table search aur status chip filter
- Sidebar collapse (icon rail), light/dark theme — dono setting yaad rehti hai
- Interactive chart (line, bar, hover readout wala donut)
- Sab form khulte hain, dikhte hain, confirm karte hain; modal, toast, responsive layout
- Derived number — stock value, order value, shortfall count, receivable — sab demo data se
  calculate hote hain, haath se type nahi kiye gaye

**Jo backend phase me banana padega**
- Data save karna — form confirm karte hain lekin refresh ke baad data nahi rukta
- Asli login, aur Settings page pe dikhaye role permission ko lagu karna
- Asli document PDF (invoice, packing list, e-way bill), GST / e-invoice API
- Buyer aur supplier ko email/WhatsApp, file aur tech-pack upload
- Carton aur challan pe barcode/QR, bank reconciliation feed
- Audit log — kisne kab kya badla

**Demo data:** 8 order, 6 sample style, 6 vendor, 6 job work challan, 6 PO, 4 shipment,
4 payment, pura material master aur style-wise BOM — itna rakha gaya hai ki ek asli
chalta-firta mahina lage.

---

## 6. Design system

- **Colour palette** (Star Admin 2 Pro): primary orange `#F29F67` aur charcoal `#1E1E2C`;
  support me blue `#3B8FF3`, teal `#34B1AA`, gold `#E0B50F`. Background warm Athens-grey
  `#F6F4F1`. Pura dark theme `#1E1E2C` surface ke saath.
- **Font:** headings aur bade number **Roboto Slab**, baaki pura UI **Outfit** — bas ye do.
- **Currency:** sab jagah Indian format — ₹ ke saath lakh/crore (₹9.89 Cr, ₹79.68 L).
- **Component:** tone-wise glow wale KPI card, status pill, progress bar, stepper, timeline,
  kanban card, sample swatch card, sticky header wale data table, modal, toast, alert note.
- **Accessibility:** keyboard focus ring, `Ctrl+K` search, `prefers-reduced-motion` ka dhyan,
  aur colour kabhi akela signal nahi hai — har status ke saath text bhi likha hai.
- **Zero dependency.** Koi framework nahi, koi build step nahi. Sab chart haath se banaye
  SVG hain, isliye file turant khulti hai.

---

*Ye demo client review ke liye banaya gaya hai. Layout, workflow aur terminology sab change
ho sakta hai — ye final specification nahi, baat shuru karne ke liye hai.*
