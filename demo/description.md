# Afion International — Apparel Export ERP
### Demo Guide (Hinglish) — kaun page kya kaam karta hai

Ye document batata hai ki demo me kya kya hai — screen by screen. Kaunsa page business ke
kaunse part ko handle karta hai, usme kaunsa data dikhta hai, aur har button kya karta hai.

**File:** `index.html` — ek hi single file hai (HTML + CSS + JS sab andar hi inline hai).
Koi server nahi, koi installation nahi. Bas double-click karo, kisi bhi browser me khul jayega.

**Navigation:** ye single-page app hai jo URL hash pe chalta hai, isliye koi bhi screen
direct khol sakte ho ya bookmark kar sakte ho — jaise `index.html#orders`,
`index.html#gate`, `index.html#order:AFI-1042`.

> **Note:** fonts (Outfit + Roboto Slab) Google se aate hain, isliye pehli baar internet
> chahiye. Internet na ho to bhi page chalega, bas font local fallback pe chala jayega.

---

## 0. Is ERP ka sabse bada concept — MATERIAL KAHAN HAI?

Puri system ek hi sawaal ke around bani hai: **maal is waqt kahan pada hai?**
Kisi bhi material ya order ke liye user ye sab ek jagah dekh sakta hai:

- Kitna **required** tha?
- Kitna **order** kiya?
- Kitna **receive** hua?
- Kitna **remaining** hai?
- Kitna **factory ke andar (in-house)** hai?
- Kitna **vendor ke paas** hai — aur **kaunse vendor** ke paas?
- Kitna **wapas aa gaya**, kitna **abhi pending** hai?
- **Agla process** kya hai?

**Sabse important baat:** ye saare status kahin likhe hue nahi hain. Ye sab quantity se
**calculate** hote hain. Matlab agar 10,000 bheja aur 0 wapas aaya to system khud
`OUTSOURCED` dikhayega; 4,000 aaya to `PARTIALLY IN-HOUSE`; pura 10,000 aaya to `IN-HOUSE`.
Koi bhi label haath se set nahi kiya gaya.

---

## 1. COMPLETE ERP WORKFLOW DIAGRAM

Neeche pura process step-by-step hai. Har step ke aage **bracket me page ka naam** likha hai —
matlab wo kaam ERP ke kaunse page pe hota hai.

Legend: `◆` = decision point (do raaste) · `↺` = loop (wapas peeche jaata hai) ·
`▓` = quantity yahan change hoti hai · `★` = naya module

### 1.1 Visual diagram (picture)

![Afion International ERP — complete workflow diagram](workflow-diagram.svg)

> Ye picture `workflow-diagram.svg` file se aati hai (isi folder me hai). Har markdown
> preview ise dikha dega — koi extension ki zaroorat nahi. Zoom karna ho to file ko
> browser me alag se kholo (SVG hai, kitna bhi zoom karo, blur nahi hoga).
> Har box ke right side me **orange badge** me page ka naam likha hai.

### 1.2 Master diagram — text version (poori detail ke saath)

```
╔══════════════════════════════════════════════════════════════════════════════════╗
║  PHASE 1 — SAMPLING (order se pehle)                                             ║
╚══════════════════════════════════════════════════════════════════════════════════╝

   Buyer enquiry / tech pack aata hai
        │                                                        [Sample Development]
        ▼
   1. Sample request banao                                       [Sample Development]
      (buyer, style no, description, sample type, pcs,            → New Sample Request
       target date, fabric, colourways, tech pack notes)             modal
        │
        ▼
   2. Pattern making → sampling room me sample banta hai          [Sample Development]
        │
        ▼
   3. Sample client ko bheja gaya                                 [Sample Development]
        │
        ▼
   ◆ 4. CLIENT REVIEW — client kya bola?
        │
        ├──► "Changes chahiye"  → Log Comment likho               [Sample Development]
        │         │                → New Round banao (Round 2, 3…)   → Log Comment /
        │         │                                                     New Round
        │         ↺ wapas step 3 pe (jab tak approve na ho)
        │
        ├──► "Reject / style drop"  → Rejected pill · yahin khatam [Sample Development]
        │
        └──► "APPROVED" ✓
                  │
                  ▼
   5. PP Sample approved — status `Approved`                      [Sample Development]
        │
        ▼
   ★ 6. SPECIFICATION SHEET ka kaam shuru                        [Sample Development]
        │                                                          → Spec Sheet modal
        ├── Generate Specification Sheet
        │     (client/buyer, brand, style no, sample no, revision no,
        │      description, sample type, fabric, colour, size range,
        │      size breakdown, accessories, special instructions,
        │      buyer comments history, approval date, approved by)
        │        │
        │        └──► Preview → Print / Save as PDF (browser print)
        │
        ├── Upload Specification (PDF / DOC / DOCX only)
        │        │
        │        └──► ◆ galat file? → reject + error toast
        │             sahi file?    → v1 save · uploader + date record
        │
        └── Baad me: View | Download | Replace (v1 → v2 → v3…)
        │
        ▼
   7. CONVERT TO ORDER dabao                                      [Sample Development]
        │                                                          → Convert to Order
        │   Ye data apne aap order me chala jata hai (locked):        modal
        │   client · brand · style no · sample no · sample revision ·
        │   description · fabric · colour · size · accessories ·
        │   specification sheet reference
        ▼

╔══════════════════════════════════════════════════════════════════════════════════╗
║  PHASE 2 — ORDER CREATION                                                        ║
╚══════════════════════════════════════════════════════════════════════════════════╝

   8. Order ki commercial detail bharo                            [Orders]
      (order qty, cutting qty, ship date, payment terms,           → Create Order modal
       shipment mode, priority, size breakdown %)
        │
        ▼
   9. ORDER CONFIRMED — register me aa gaya                       [Orders]
        │                                                          → All Orders table
        ▼
  10. Order Detail khulta hai — yahan se pura order chalta hai    [Order Detail]
      · 9-stage lifecycle stepper
      · ★ Order Control Tower (12 gate)
      · Bill of Material
      · Size breakdown
      · ★ Material & Process Movement
      · ★ Material Movement Timeline
      · ★ Source Sample & Specification Sheet
        │
        ▼

╔══════════════════════════════════════════════════════════════════════════════════╗
║  PHASE 3 — MATERIAL PLANNING & STOCK CHECK                                       ║
╚══════════════════════════════════════════════════════════════════════════════════╝

  11. BOM explosion — kitna material lagega?                      [Material Planning]
      ▓ Required = Per Piece × Order Qty × (1 + Wastage%)
        │
        ▼
  12. Stock check                                                  [Stock & Inventory]
      ▓ Physical Stock (godown me actual)
      ▓ Reserved Stock (dusre order ke liye block)
      ▓ Free Stock = Physical − Reserved
      ▓ At Vendor (job work pe bahar — stock me NAHI)
      ▓ On Order (PO pe hai, gate entry nahi hua — stock me NAHI)
        │
        ▼
   ◆ 13. Material available hai?
        │
        ├──► HAAN → material order ke against RESERVE ho gaya      [Stock & Inventory]
        │            │
        │            └────────────────────────────► seedha PHASE 6 (Job Work)
        │
        └──► NAHI → ▓ Shortage = Required − Free Stock             [Material Planning]
                      (minimum 0)                                   → Raise N PO button
                      │
                      ▼
                    Order Stock / Purchase Requirement             [Stock & Inventory]
                    (material, code, category, required qty, UOM,   → Order Stock
                     supplier, against order, required by,             (kisi bhi row se)
                     expected delivery, rate, remarks)
                      │
                      ▼

╔══════════════════════════════════════════════════════════════════════════════════╗
║  PHASE 4 — PROCUREMENT (purchase → gate → stock)                                 ║
╚══════════════════════════════════════════════════════════════════════════════════╝

  14. Purchase Order banao                                         [Purchase Orders]
      (supplier, against order, material, qty, rate,                → New PO modal
       delivery date, payment terms, delivery point, spec)
        │
        ▼
  15. PO status: `Ordered` → `In Transit`                          [Purchase Orders]
      ▓ Ordered Qty set ho gayi · Received = 0 · Remaining = Ordered
        │
        ▼
  16. Maal truck se factory ke gate pe pahunchta hai
        │
        ▼
   ★ 17. GATE MAN VERIFICATION                                     [Gate Entry] ★ NAYA
      (gate entry no, PO no, supplier, material, vehicle number,
       driver name, delivery challan, supplier invoice, date, time,
       received by, inspection result, remarks)
        │
        │   Live calculation jaise hi quantity type karo:
        │   ▓ Total Received = Previously Received + Current Receipt
        │   ▓ Remaining = Ordered − Total Received
        │
        ▼
   ◆ 18. VALIDATION — Current Receipt ≤ Remaining ?
        │
        ├──► NAHI (zyada daal diya) → 🔴 ERROR:                    [Gate Entry]
        │      "Cannot receive 8,000. Only 6,000 units are pending
        │       against this purchase order."
        │      Confirm button DISABLE · kuch bhi update nahi hota
        │      ↺ wapas sahi quantity daalo
        │
        └──► HAAN → Confirm Gate Entry
                  │
                  ▼
  19. ▓▓ CONFIRM HONE PE YE SAB EK SAATH HOTA HAI ▓▓
      · GRN number generate hota hai                               [Gate Entry]
      · STOCK BADHTA HAI (sirf ab — pehle nahi!)                   [Stock & Inventory]
      · PO ka Received badhta hai                                  [Purchase Orders]
      · PO ka Remaining ghata hai                                  [Purchase Orders]
      · Ledger me entry jaati hai                                  [Stock → Ledger]
      · Order ka material status update hota hai                   [Order Detail]
      · Success toast aata hai
        │
        ▼
   ◆ 20. Pura maal aa gaya ya thoda?
        │
        ├──► THODA AAYA → status `Partially Received`               [Purchase Orders]
        │      PO khula rehta hai · Receiving History me entry add
        │      ↺ wapas step 16 pe — agli installment ke liye
        │      (jitni installment ho, koi limit nahi)
        │
        │      Example: PO-2295 → 6,200 mtr ordered
        │        Receipt 1: +2,000 → total 2,000 → remaining 4,200
        │        Receipt 2: +2,000 → total 4,000 → remaining 2,200
        │        Receipt 3: +2,200 → total 6,200 → remaining 0 ✓
        │
        └──► PURA AAYA → status `Fully Received` ✓                  [Purchase Orders]
                  │
                  ▼

╔══════════════════════════════════════════════════════════════════════════════════╗
║  PHASE 5 — ACCESSORIES (button, label, tag, lace, zip, thread)                    ║
╚══════════════════════════════════════════════════════════════════════════════════╝

  21. Har order ka accessory requirement dekho                      [Accessories]
      ("12 button + 1 label + 1 tag + poly bag per pc")
        │
        ▼
   ◆ 22. Accessory stock hai?
        │
        ├──► NAHI → Shortfall → PO raise                            [Accessories]
        │      ↺ PHASE 4 wapas (gate entry se hi aayega)
        │
        └──► HAAN → aage
                  │
   ◆ 23. Accessory pe koi process karana hai? (jaise tag printing)
        │
        ├──► HAAN → ↺ PHASE 6 (accessory bhi outsource hoti hai)     [Job Work]
        │      Example: 10,000 hang tag bheje → 6,000 wapas →
        │      `PARTIALLY IN-HOUSE` · 4,000 vendor ke paas
        │
        └──► NAHI → seedha production/packing me use hogi
                  │
                  ▼

╔══════════════════════════════════════════════════════════════════════════════════╗
║  PHASE 6 — JOB WORK / OUTSOURCING (material factory se bahar)                     ║
╚══════════════════════════════════════════════════════════════════════════════════╝

  24. Process aur vendor select karo                                [Vendors]
      Process: Printing · Dyeing · Softening · Washing ·             → Vendor Master
      Embroidery · Cutting · Stitching · Finishing · Other              (rate, capacity,
      (vendor master se hi aata hai, alag list nahi)                     on-time %, rating)
        │
        ▼
  25. Job Work Challan issue karo                                   [Job Work]
      (against order, process, vendor, rate, material issued,        → New Job Work
       issue qty, issue date, expected return, instructions)            Challan modal
        │
        ▼
  26. ▓ Material factory se BAHAR chala gaya                        [Job Work]
      Status: `OUTSOURCED` · Location: vendor ka naam
      ▓ Vendor Pending = Sent Qty − Total Returned  (= pura sent)
      ▓ Ye quantity ab physical stock me NAHI hai
        │
        ▼
  27. Vendor apna kaam karta hai (printing / dyeing / cutting…)
        │
        ▼
  28. Processed material factory wapas aata hai
        │
        ▼
   ★ 29. GATE MAN — JOB WORK RETURN entry                          [Gate Entry] ★ NAYA
      (job work challan, order, vendor, process, material,
       quantity sent, previously returned, current returned,
       remaining with vendor, vehicle number, vendor challan,
       date, received by, remarks)
        │
        ▼
   ◆ 30. VALIDATION — Current Return ≤ Vendor Pending ?
        │
        ├──► NAHI → 🔴 error, confirm disable                        [Gate Entry]
        │      ↺ sahi quantity daalo
        │
        └──► HAAN → Confirm
                  │
                  ▼
  31. ▓ Stock update · ledger entry · order status update
        │
        ▼
   ◆ 32. LOCATION AB KYA HAI? (quantity se khud calculate hota hai)
        │
        ├──► Returned = 0        → `OUTSOURCED`                      [Job Work]
        │                          Location: vendor
        │
        ├──► Returned < Sent     → `PARTIALLY IN-HOUSE`              [Job Work]
        │                          Location: "8,000 in-house /
        │                                     10,000 at Shakti Dyeing"
        │      ↺ wapas step 28 pe — agli return installment
        │      (jitni installment ho, koi limit nahi)
        │
        └──► Returned = Sent     → `IN-HOUSE` ✓                      [Job Work]
                                   Location: Factory
                                   Status: Received / Completed
                  │
                  ▼

╔══════════════════════════════════════════════════════════════════════════════════╗
║  PHASE 7 — PRODUCTION (har stage in-house YA outsourced)                          ║
╚══════════════════════════════════════════════════════════════════════════════════╝

  33. Har production stage ke liye EXECUTION TYPE decide karo        [Production Floor]
        │
        ├──► `IN-HOUSE`   → apni line pe kaam (Line 1, 2, 3…)
        └──► `OUTSOURCED` → vendor ke paas → ↺ PHASE 6 ka pura loop
        │
        ▼
  34. Stage 1 — CUTTING                                             [Production Floor]
      ▓ Planned / Completed / Pending = Planned − Completed
      Example: OUTSOURCED · Precision Cutting · 12,000 planned /
               8,000 received / 4,000 pending · `Partially Received`
        │
        ▼
  35. Stage 2 — STITCHING                                           [Production Floor]
      Example: IN-HOUSE · Line 3 & 4 · 7,400 / 12,000 · `In Process`
        │
        ▼
  36. Stage 3 — FINISHING                                           [Production Floor]
      Example: OUTSOURCED · Perfect Finish Studio · `Pending`
        │
        ▼
  37. Daily production log karo                                     [Production Floor]
      (order, stage, line, date, output qty, rejection, manpower,     → Log Production
       supervisor)                                                       modal
        │
        ▼
  38. QC / DHU check (defects per 100 units)                         [Production Floor]
        │
        ▼

╔══════════════════════════════════════════════════════════════════════════════════╗
║  PHASE 8 — PACKING                                                                ║
╚══════════════════════════════════════════════════════════════════════════════════╝

  39. Packing material ka stock check                                [Packing & Cartons]
      (export carton, poly bag, BOPP tape, silica gel,
       corner protector, shipping mark sticker)
      ▓ Balance = In Stock − Required
        │
        ▼
   ◆ 40. Packing material poora hai?
        │
        ├──► NAHI → `Reorder Now` (laal) → PO raise                  [Packing & Cartons]
        │      ↺ PHASE 4 (gate entry se aayega)
        │      Order Control Tower me: **Packing = BLOCKED** 🔴       [Order Detail]
        │
        └──► HAAN → aage
                  │
                  ▼
  41. Carton plan — pack ratio, pcs per carton, total carton         [Packing & Cartons]
      (solid colour / ratio pack 1-2-2-1 / ratio 2-2-1)
        │
        ▼
  42. Packing list generate                                          [Packing & Cartons]
        │
        ▼

╔══════════════════════════════════════════════════════════════════════════════════╗
║  PHASE 9 — DISPATCH & EXPORT DOCUMENTS                                            ║
╚══════════════════════════════════════════════════════════════════════════════════╝

  43. Export invoice banao                                           [Dispatch]
      (order, invoice date, shipment mode, port of loading,           → Create Export
       port of discharge, incoterm FOB/CIF/CNF/EXW, cartons,             Invoice modal
       gross weight, invoice value, payment method)
        │
        ▼
  44. Ek saath saare document generate hote hain                     [Dispatch]
      · Commercial Invoice    · Packing List
      · E-Way Bill            · Delivery Challan
      · Certificate of Origin · GSP Form A
      · Airway Bill / Bill of Lading
        │
        ▼
   ◆ 45. EXPORT KAISE HOGA?
        │
        ├──► BY AIR → Airway Bill · DEL → Manchester                 [Dispatch]
        │             (urgent replenishment)
        │
        └──► BY SEA → Bill of Lading · Nhava Sheva / Mundra          [Dispatch]
                      → Antwerp / Barcelona / Felixstowe
        │
        ▼
  46. Factory stuffing → container seal                              [Dispatch]
        │
        ▼
  47. Customs clearance → shipping bill number                       [Dispatch]
        │
        ▼
  48. Shipped on board → BL / AWB number                             [Dispatch]
        │
        ▼
  49. In transit → tracking timeline                                 [Dispatch]
        │
        ▼
  50. Buyer warehouse me delivered                                   [Dispatch]
        │
        ▼

╔══════════════════════════════════════════════════════════════════════════════════╗
║  PHASE 10 — PAYMENT & ORDER CLOSE                                                 ║
╚══════════════════════════════════════════════════════════════════════════════════╝

   ◆ 51. PAYMENT KIS METHOD SE AAYEGA?
        │
        ├──► LETTER OF CREDIT (LC)                                   [Payments]
        │      LC milestones:
        │      1. LC receive aur check hua (HSBC · 60/90 days)
        │      2. Amendment (shipment date extend)
        │      3. Goods shipped, docs prepare hue
        │      4. Bank me documents negotiate hue
        │      5. Payment credit hua
        │
        └──► T/T (Telegraphic Transfer)                              [Payments]
               30% advance + 70% balance
        │
        ▼
  52. Payment receipt record karo                                    [Payments]
      (invoice, method, amount received, exchange rate, bank,         → Record Payment
       credit date, reference / BRC no, bank charges, remarks)           Receipt modal
        │
        ▼
  53. ▓ Payment Pending = Invoice Amount − Amount Received           [Payments]
      Status: `Awaited` → `Partial` → `Received`
        │
        ▼
   ◆ 54. Pura payment aa gaya?
        │
        ├──► NAHI → `Partial` · ↺ step 52 (agli receipt)             [Payments]
        │
        └──► HAAN → `Received` ✓
                  │
                  ▼
  55. ✅ ORDER CLOSED                                                [Orders / Order Detail]
      Order Control Tower ke saare 12 gate green


╔══════════════════════════════════════════════════════════════════════════════════╗
║  YE SAB PURE PROCESS KE SAATH-SAATH CHALTA REHTA HAI                              ║
╚══════════════════════════════════════════════════════════════════════════════════╝

  ★ Order Control Tower — 12 gate ka live status                    [Order Detail]
  ★ Material & Process Movement — required / in-house /
    outsourced / pending / location                                  [Order Detail]
  ★ Material Movement Timeline — maal ka physical aana-jaana         [Order Detail]
  ★ Quantity Ledger — opening → receipt → issue → return → closing   [Stock → Ledger]
  ★ Gate Register — is session ki saari gate entry                   [Gate Entry]
    Dashboard KPI + derived alerts                                   [Dashboard]
    Reports — 7 standard report + chart                              [Reports]
    Users & roles, company/export setup                              [Users & Settings]
```

### 1.3 Decision points — ek nazar me

| # | Decision | Raaste | Page |
|---|---|---|---|
| 4 | Client review ka result | Changes / Reject / Approve | Sample Development |
| 13 | Material available hai? | Reserve karo / Shortage → PO | Material Planning + Stock |
| 18 | Receipt ≤ Remaining? | Error + block / Confirm | **Gate Entry** |
| 20 | Pura maal aaya? | Partially Received (loop) / Fully Received | Purchase Orders |
| 22 | Accessory stock hai? | PO raise / aage badho | Accessories |
| 23 | Accessory pe process? | Job work / seedha use | Accessories + Job Work |
| 30 | Return ≤ Vendor Pending? | Error + block / Confirm | **Gate Entry** |
| 32 | Kitna wapas aaya? | OUTSOURCED / PARTIALLY IN-HOUSE / IN-HOUSE | Job Work |
| 33 | Stage kaun karega? | In-house / Outsourced | Production Floor |
| 40 | Packing material poora? | Reorder + Blocked / aage | Packing + Order Detail |
| 45 | Export kaise? | By Air / By Sea | Dispatch |
| 51 | Payment method? | LC / T/T | Payments |
| 54 | Pura payment aaya? | Partial (loop) / Received | Payments |

### 1.4 Loops — kaunsa kaam baar-baar hota hai

| Loop | Kab tak chalta hai | Page |
|---|---|---|
| **Sample revision** | Jab tak client approve na kare (Round 1, 2, 3…) | Sample Development |
| **Purchase installment** | Jab tak `Remaining = 0` na ho | Purchase Orders + Gate Entry |
| **Job work return installment** | Jab tak `Vendor Pending = 0` na ho | Job Work + Gate Entry |
| **Outsourced production stage** | Har outsourced stage PHASE 6 ka pura loop dohrata hai | Production + Job Work |
| **Payment receipt** | Jab tak `Payment Pending = 0` na ho | Payments |

### 1.5 Page → kaunsa process (ulta index)

| Page | Is page pe ye process hote hain |
|---|---|
| **Dashboard** | Puri factory ki position, derived alerts, material outside, gate pending |
| **Sample Development** | Sample request, sampling, client review, revision rounds, approval, **specification sheet generate / upload / view / download / replace**, convert to order |
| **Orders** | Order confirm, order register, stage-wise filter |
| **Order Detail** | Lifecycle stepper, **Control Tower (12 gate)**, BOM, size breakdown, **material & process movement**, **movement timeline**, source sample + spec sheet |
| **Stock & Inventory** | Physical / reserved / free, at vendor, on order, stock update (gate se), **order stock**, **movement ledger** |
| **Material Planning** | BOM explosion, requirement calculation, shortage nikalna, PO suggest karna |
| **Purchase Orders** | PO banana, ordered / received / remaining, **installment receiving**, **receiving history**, GRN |
| **Accessories** | Accessory stock, per-order requirement, shortfall, accessory outsourcing |
| **Vendors** | Vendor master, 8 process category, rate, capacity, on-time %, rating |
| **Job Work** | Challan issue, material bahar bhejna, **OUTSOURCED / PARTIALLY IN-HOUSE / IN-HOUSE**, vendor pending, **return history**, installment returns |
| **Production Floor** | Execution type (in-house / outsourced), cutting / stitching / finishing / packing, planned vs completed vs pending, location, daily log, DHU |
| **★ Gate Entry** | Gate man verification, vehicle / driver / challan / invoice, **quantity validation**, over-receiving block, GRN generate, **stock update**, gate register |
| **Packing & Cartons** | Packing material check, balance, reorder, carton plan, pack ratio, packing list |
| **Dispatch** | Export invoice, saare document, **By Air / By Sea**, customs, BL/AWB, shipment tracking |
| **Payments** | LC / T/T, LC milestones, receipt record, payment pending, realisation days |
| **Reports** | On-time delivery, capacity, wastage, margin, 7 standard report, chart |
| **Users & Settings** | Team, roles, module permission, company / IEC / GSTIN / port setup |

### 1.6 Mermaid source (optional — sirf tab kaam ka hai jab aapko diagram edit karna ho)

Upar wali picture (`workflow-diagram.svg`) har jagah dikh jati hai, isliye aapko ye
block chhune ki zaroorat nahi. Ye sirf un logon ke liye hai jo diagram ko GitHub ya
Mermaid Live Editor me **edit** karna chahte hain.

<details>
<summary>Mermaid code dekhne ke liye click karo</summary>

```mermaid
flowchart TD
    A[Buyer enquiry] --> B["Sample request<br/>(Sample Development)"]
    B --> C["Sample sent to client<br/>(Sample Development)"]
    C --> D{Client review?}
    D -- Changes --> E["Log comment + New round<br/>(Sample Development)"]
    E --> C
    D -- Reject --> X[Style dropped]
    D -- Approved --> F["Specification Sheet<br/>generate / upload<br/>(Sample Development)"]
    F --> G["Convert to Order<br/>(Sample Development)"]
    G --> H["Order confirmed<br/>(Orders)"]
    H --> I["BOM explosion<br/>(Material Planning)"]
    I --> J["Stock check: free = physical - reserved<br/>(Stock & Inventory)"]
    J --> K{Material available?}
    K -- No --> L["Order Stock + Raise PO<br/>(Stock / Purchase Orders)"]
    L --> M["Material arrives at gate"]
    M --> N["GATE MAN verification<br/>(Gate Entry)"]
    N --> O{"Receipt within pending balance?"}
    O -- No --> P["ERROR - blocked<br/>(Gate Entry)"]
    P --> N
    O -- Yes --> Q["Stock increases, PO received up,<br/>remaining down<br/>(Gate Entry to Stock)"]
    Q --> R{Fully received?}
    R -- Partial --> M
    R -- Full --> S["Material reserved<br/>(Stock & Inventory)"]
    K -- Yes --> S
    S --> T["Job work challan issued<br/>(Vendors + Job Work)"]
    T --> U["OUTSOURCED - at vendor<br/>(Job Work)"]
    U --> V["Vendor processing"]
    V --> W["Return gate entry<br/>(Gate Entry)"]
    W --> Y{How much returned?}
    Y -- Partial --> Z1["PARTIALLY IN-HOUSE<br/>(Job Work)"]
    Z1 --> V
    Y -- All --> Z2["IN-HOUSE - Factory<br/>(Job Work)"]
    Z2 --> AA{"Stage in-house or outsourced?<br/>(Production Floor)"}
    AA -- Outsourced --> T
    AA -- In-house --> AB["Cutting to Stitching to Finishing<br/>(Production Floor)"]
    AB --> AC["QC / DHU<br/>(Production Floor)"]
    AC --> AD{"Packing material enough?<br/>(Packing & Cartons)"}
    AD -- No --> AE["Reorder - Packing BLOCKED<br/>(Packing / Order Detail)"]
    AE --> L
    AD -- Yes --> AF["Carton plan + packing list<br/>(Packing & Cartons)"]
    AF --> AG["Export invoice + documents<br/>(Dispatch)"]
    AG --> AH{By Air or By Sea?}
    AH -- Air --> AI["AWB - DEL to Manchester<br/>(Dispatch)"]
    AH -- Sea --> AJ["BL - Nhava Sheva to Antwerp<br/>(Dispatch)"]
    AI --> AK{"Payment method?<br/>(Payments)"}
    AJ --> AK
    AK -->|LC| AL["LC milestones to negotiation<br/>(Payments)"]
    AK -->|"T/T"| AM["30% advance + 70% balance<br/>(Payments)"]
    AL --> AN{Payment complete?}
    AM --> AN
    AN -- Partial --> AM
    AN -- Yes --> AO["ORDER CLOSED<br/>(Orders / Order Detail)"]
```

</details>

---

## 2. Global shell — ye har page pe rehta hai

| Cheez | Kaam |
|---|---|
| **Sidebar** | 16 module, 6 group me: Merchandising, Materials, Production, **Receiving**, Export & Finance, System |
| **Collapse toggle** | Top bar me panel icon dabao — sidebar sirf **icon wala 78px rail** ban jata hai. Hover pe tooltip. Setting yaad rehti hai |
| **Breadcrumb** | Apne aap update — `Group / Page / Record` |
| **Live chip** | `● Unit 1 · Noida · Live` — blink karta dot |
| **Global search** | `Ctrl + K` shortcut |
| **Theme toggle** | Pura light ⇄ dark mode, setting yaad rehti hai |
| **User block** | `Saurav Mishra · Merchandising Head` |
| **Mobile** | 980px se chhote screen pe sidebar drawer ban jata hai |

---

## 3. Page-wise features

### 3.1 Dashboard — `#dashboard`
**Kaam:** ek hi screen pe puri factory ki position.

- **Hero banner** — greeting + 5 figure: Live Orders, Pieces in WIP, Shipments Due,
  On-Time Delivery, Unit Capacity.
- **Pehle 4 KPI card** — Live Order Value (₹), Pieces in Production, Material Shortfall,
  Payment Receivable.
- **NAYE 4 KPI card** (sab live calculate hote hain):
  - **Material Outside** — kitna maal is waqt vendors ke paas hai, aur kitne vendors ke paas
  - **Awaiting Gate Entry** — kitne document gate verification ka wait kar rahe hain
  - **Partially Received POs** — kitne PO adhoore receive hue, kitni quantity aana baaki hai
  - **Gate Entries Verified** — is session me kitni entry post ki
- **Order Pipeline stepper** — 7 stage live count ke saath.
- **Dispatch trend line chart** — is season vs pichhla season.
- **Production Split donut** — hover karo to beech ka number us stage ka ban jata hai.
- **"Needs Your Action" list — ab ye sab derived hai** (haath se likhi nahi):
  - 🔴 **Material Shortage** — `X mtr short against reserved orders` (agar PO laga hai to wo bhi likha aata hai)
  - 🟡 **Purchase Partially Received** — `PO-2295 — 4,000 of 6,200 in · 2,200 remaining`
  - 🔴 **Job Work Overdue** — `JW-0768 — X pcs still at Perfect Finish · due date nikal gayi`
  - 🟡 **Material at Vendor** — `X mtr printing pending at Kalpana Printers`
  - 🟡 **Gate Verification Pending** — `N document gate entry ka wait kar rahe hain`
  - 🟢 **Job Work Received** — `X mtr pura wapas aa gaya · ab in-house`
- **Live Orders table** — click karo to pura order khulta hai.

### 3.2 Sample Development — `#samples`
**Kaam:** order se pehle ka stage, aur **specification sheet** ka pura kaam.

**Workflow:**
```
Sample Created → Sample Sent → Client Review → Changes Requested
→ New Revision → Client Review → Approved → Specification Sheet → Create Order
```

- KPI: Active Sample Styles, Awaiting Buyer Comments, Approved → Order Ready, Avg Rounds.
- **Har style ka card** — swatch, style no, buyer, status pill, aur **round-by-round timeline**
  (purana history waise hi hai, kuch hataya nahi gaya).
- **NAYA — Approved sample pe Specification Sheet section aa jata hai:**
  - Agar upload nahi hai: `Not uploaded` pill + **Generate Sheet** aur **Upload Specification** button
  - Agar upload hai: file name, type, **version (v1, v2, v3…)**, kisne upload kiya, kab kiya —
    aur **View | Download | Replace** button
- **Generate Specification Sheet** — approved sample ka data leke ek professional document
  banta hai jisme: Client/Buyer, Brand, Style No, Sample No, Revision No, Product Description,
  Sample Type, Fabric Type, Colour, Size Range, **Size Breakdown table**, Accessories,
  Special Instructions, **Buyer Comments ka pura round history**, Approval Date, Approved By,
  aur do signature block.
  - **Print / Save as PDF** button browser ka print use karta hai
    *(ye backend PDF nahi hai — browser print-to-PDF hai, ye clear rakha gaya hai)*
- **Upload** — sirf **PDF, DOC, DOCX** allowed. Galat file (jaise .txt) reject ho jati hai.
  Upload hone pe success toast aata hai aur version apne aap badhta hai (v1 → v2).
- **Convert to Order** — ab ye pehle se bahut behtar hai. Ek modal khulta hai jisme:
  - **Upar se aaya hua data (locked)**: Client, Brand, Style No, Sample No, Sample Revision,
    Product Description, Fabric, Colour, Size Range, Accessories, **Specification Sheet reference**
  - **Aapko sirf ye bharna hai**: Order Quantity, Cutting Quantity, Ship Date, Payment Terms,
    Shipment Mode, Priority, Size Breakdown %

### 3.3 Orders — `#orders`
**Kaam:** sabhi confirm order ka register. (Pehle jaisa hi — 11 column, 8 filter chip, search.)

### 3.4 Order Detail — `#order:AFI-1042`
**Kaam:** ek order ki puri sacchai. Yahan sabse zyada naya kaam hua hai.

- **9-stage lifecycle stepper** (pehle jaisa).
- **NAYA — Order Control Tower:** 12 gate, har ek ka live status:
  1. **Sample** — approved ✓
  2. **Specification** — uploaded ✓ / not uploaded
  3. **Order** — confirmed + quantity
  4. **Material** — available ya kitni line short hai
  5. **Procurement** — kitna pending hai ya fully received
  6. **Job Work** — kitna vendor ke paas hai ya sab wapas aa gaya
  7. **Production** — kitne operation complete hue (jaise 1/4)
  8. **QC** — passed / pending
  9. **Packing** — ready ya **blocked** (BOPP tape short hone pe blocked)
  10. **Dispatch** — Air / Sea + status
  11. **Payment** — LC / T/T + status
  12. **Closed** — open ya closed
- KPI: Order Quantity, FOB Value, Ship Date, Completion %.
- **Bill of Material table** — per pc, wastage, required, free stock, Available/Shortfall.
- **Size Breakdown** aur **Order Activity timeline** (pehle jaise).
- **NAYA — Material & Process Movement table:**

  | Item | Type | Required/Sent | In-house | Outsourced | Pending | Location | Status |
  |---|---|---|---|---|---|---|---|
  | Cotton Poplin | Material | 20,412 | 15,300 | 2,200 | 2,912 | Factory + Vendor | Mixed |
  | Printing | Process | 12,000 | 0 | 12,000 | — | Kalpana Printers | Outsourced |
  | Cutting | Process | 12,000 | 8,000 | 4,000 | — | 8,000 in-house / 4,000 at vendor | Mixed |

- **NAYA — Material Movement Timeline:** maal ka physical aana-jaana date ke saath —
  `+5,000 m Factory` → `−5,000 m Shakti Dyeing (OUTSOURCED)` → `+3,000 m Factory
  (PARTIALLY IN-HOUSE)` → `+2,000 m (IN-HOUSE)`.
- **NAYA — Source Sample & Specification panel:** kaunse sample se ye order bana,
  aur uski specification sheet — **View / Download** button ke saath. Neeche is order ke
  saare job work challan bhi location pill ke saath dikhte hain.

### 3.5 Stock & Inventory — `#stock`
**Kaam:** godown. Ab **physical vs reserved vs free** ka farak saaf dikhta hai.

- KPI: Stock Value, Below Reorder/Out, **Awaiting Gate Entry**, **Out at Vendors**.
- **NAYA — upar ek strip:** Physical Stock (all SKUs) · Reserved for Orders · Free Stock ·
  Material at Vendors.
- **Material Master table me naye column:**
  - **Physical** — godown me actually kitna hai
  - **Reserved** — order ke against block hai
  - **Free** — `Free = Physical − Reserved` (minus me ho to laal)
  - **NAYA: At Vendor** — kitna job work pe bahar gaya hua hai (ye physical stock me **nahi** hai)
  - **NAYA: On Order** — kitna PO pe hai lekin abhi gate entry nahi hua (ye bhi stock me nahi hai)
- **Order Stock** button — kisi bhi row se direct purchase requirement bana sakte ho.
- **Material pe click karo → Movement Ledger khulta hai:**
  Opening → Purchase Receipts (+) → Issued to Job Work (−) → Job Work Returns (+) →
  Current Physical, aur neeche har transaction date, reference, location aur status ke saath.

### 3.6 Material Planning — `#planning`
**Kaam:** wahi calculator (pehle jaisa hi kaam kar raha hai, kuch toda nahi gaya).

- Style select karo, quantity type karo — turant calculate:
  - `Required = per piece × quantity × (1 + wastage%)`
  - `Free Stock = Physical − Reserved`
  - `Shortfall = Required − Free Stock` (minus me kabhi nahi)
  - `Buy Cost = Shortfall × rate`
- Neeche total procurement cost, aur shortfall ho to **Raise N PO** button.

### 3.7 Purchase Orders — `#po`
**Kaam:** ab ye sirf PO list nahi hai — **installment receiving** ka pura system hai.

- KPI: Open POs, PO Value Open, **Partially Received**, **Quantity Pending**.
- **Table me ab teen alag column hain** (ye sabse important change hai):
  - **Ordered** — kitna order kiya
  - **Received** — ab tak kitna aaya (saare installment ka total)
  - **Remaining** — `Remaining = Ordered − Total Received`
- **Status derived hai:** kuch nahi aaya → `Ordered` / `In Transit`;
  thoda aaya → `Partially Received`; pura aaya → `Fully Received`.
- **PO number pe click karo → Receiving History khulti hai:**

  | Receipt | Date | Received | Total Received | Remaining | Checked By |
  |---|---|---|---|---|---|
  | GRN-0001 | 17 Aug | +2,000 | 2,000 | 4,200 | Gate Man |
  | GRN-0002 | 19 Aug | +2,000 | 4,000 | 2,200 | Gate Man |

  Ye table poori tarah calculate hoti hai — har row ke baad ka balance apne aap nikalta hai.
- **Receive** button gate entry khol deta hai (direct stock me kuch nahi jaata).

### 3.8 Accessories — `#accessory`
**Kaam:** button, label, tag, lace, zip, thread.
Ab accessories bhi **outsource** ho sakti hain — jaise hang tag printing ke liye vendor ke
paas gaya: 10,000 bheja, 6,000 wapas aaya → `PARTIALLY IN-HOUSE`, baaki 4,000 vendor ke paas.
Ye Job Work page pe usi engine se dikhta hai jo fabric ke liye chalta hai.

### 3.9 Vendors — `#vendors`
**Kaam:** outsourcing partner ki master list, 8 process category ke saath
(Dyeing, Printing, Softing, Embroidery, Cutting, Stitching, Finishing, Washing).
Job work challan banate waqt yahi vendor master use hota hai — alag list nahi banayi gayi.

### 3.10 Job Work / Outsourcing — `#jobwork`
**Kaam:** yahan sabse bada upgrade hua hai. Purana sab kuch hai, upar se location tracking.

- KPI: **Material Outside** (live total), Received Back %, Overdue Challans, Fully Returned.
- **Table me naye column:**
  - **Sent** — vendor ko kitna bheja
  - **Returned** — kitna wapas aaya
  - **With Vendor** — `Vendor Pending = Sent − Total Returned`
  - **Location** — pill + detail line, jaise
    `PARTIALLY IN-HOUSE` → *29,800 in-house / 6,200 at Anand Stitching Unit*
  - **Status** — Sent to Vendor / Partially Received / Received / Overdue
- **Location kaise decide hoti hai** (ye formula se hota hai, label se nahi):
  - 0 wapas aaya → **OUTSOURCED** (Location: vendor ka naam)
  - thoda wapas aaya → **PARTIALLY IN-HOUSE** (Location: kitna andar / kitna vendor ke paas)
  - pura wapas aaya → **IN-HOUSE** (Location: Factory)
- **Challan pe click karo → Return History khulti hai** — har installment ke baad
  vendor ke paas kitna bacha, wo running balance ke saath.
- **Receive** button gate entry khol deta hai (Job Work Return).

### 3.11 Production Floor — `#production`
**Kaam:** ab production ye maan kar nahi chalta ki sab kaam factory ke andar hota hai.

- KPI: Today's Output, **Outsourced Operations**, **Pending at Vendors**, DHU.
- **Har kanban card pe ab ye dikhta hai:**
  - Operation (Cutting / Stitching / Finishing / Packing)
  - **Execution Type** — `IN-HOUSE` ya `OUTSOURCED` pill
  - Vendor ka naam ya factory line
  - Planned / Completed / **Pending** quantity
  - **Current Location**
  - Status — Pending / In Process / Partially Received / Completed / Blocked
- **NAYA — Operation Register table** neeche: har order ka har operation, execution type,
  vendor, planned, completed, pending, progress, location aur status.
- Example (AFI-1042): Cutting `OUTSOURCED` Precision Cutting 12,000 planned / 8,000 done /
  4,000 pending · Stitching `IN-HOUSE` 7,400 / 12,000 · Finishing `OUTSOURCED` Perfect Finish, pending.

### 3.12 Gate Entry / Receiving — `#gate` ← **NAYA PAGE**
**Kaam:** gate man ka module. **Jab tak gate entry confirm nahi hoti, maal stock me nahi jaata.**

- KPI: Awaiting Verification, Quantity Pending, Verified Today, With Vendors.
- **"Awaiting Gate Verification" table** — dono cheezein ek jagah:
  - **Purchase Order** ka aane wala maal
  - **Job Work Return** ka wapas aane wala maal
  - Har row me: document, type, material/party, order, Ordered/Sent, Received, **Pending**, status
- **Gate Entry form** me ye sab fields hain: Gate Entry No, document (PO ya challan),
  Supplier/Vendor, Material, Current Received Quantity, **Vehicle Number**, **Driver Name**,
  **Delivery Challan**, **Supplier Invoice**, Date, **Received By**, Inspection, Remarks.
- **Quantity Verification panel — jaise hi quantity type karte ho, live calculate hota hai:**
  ```
  Ordered: 18,000   Previously Received: 5,000   Current Receipt: 7,000
  Total Received: 12,000   Remaining: 6,000   Status: Partially Received
  ```
  - `Total Received = Previous Received + Current Receipt`
  - `Remaining = Ordered − Total Received`
- **Over-receiving rok di gayi hai:** agar 6,000 pending hai aur aap 8,000 daalte ho to
  laal error aata hai — *"Cannot receive 8,000. Only 6,000 units are pending against this
  purchase order."* — aur Confirm button disable ho jata hai.
- **Confirm karne pe ye sab ek saath hota hai:** GRN number banta hai · stock badhta hai ·
  PO/challan ka received badhta hai · remaining ghata hai · location status update hota hai ·
  ledger me entry jaati hai · toast aata hai.
- Neeche **Gate Register** — is session me post ki hui saari entry.

### 3.13 Packing & Cartons — `#packing`
**Kaam:** carton, poly bag, tape, sticker ka stock check packing se pehle.
Balance minus ho to `Reorder Now` laal me. BOPP tape short hone ki wajah se
Order Control Tower me **Packing = Blocked** dikhta hai.

### 3.14 Dispatch & Export Documents — `#dispatch`
**Kaam:** invoice, packing list, e-way bill, BL, COO — aur **By Air / By Sea**.
Document checklist aur shipment tracking timeline pehle jaisi hai.

### 3.15 Payments (LC / T-T) — `#payments`
**Kaam:** LC aur T/T se aane wala payment. `Payment Pending = Invoice Amount − Amount Received`.
LC Milestones timeline bhi hai.

### 3.16 Reports & Analytics — `#reports`
Line chart (dispatch vs realisation), buyer-wise bar chart, process cost donut,
aur 7 standard report.

### 3.17 Users & Settings — `#settings`
Team & roles (6 user), aur company/export setup (IEC, GSTIN, port, financial year).

---

## 4. Business rules (ye sab JavaScript me actually calculate hote hain)

| Rule | Formula |
|---|---|
| Purchase Order | `Remaining = Ordered − Total Received` |
| Gate Entry | `Total Received = Previous Received + Current Receipt` |
| Purchase Validation | `Current Receipt ≤ Remaining` (warna error) |
| Material Planning | `Required = Per Piece × Order Qty × (1 + Wastage%)` |
| Material Shortage | `Shortage = Required − Free Stock` (minimum 0) |
| Free Stock | `Free Stock = Physical Stock − Reserved Stock` |
| Job Work | `Vendor Pending = Sent Qty − Total Returned` |
| Job Work Validation | `Current Return ≤ Vendor Pending` |
| Production | `Production Pending = Planned − Completed` |
| Payment | `Payment Pending = Invoice Amount − Amount Received` |

**Location bhi formula se nikalti hai:**
`sent=10,000, received=0` → OUTSOURCED · `received=4,000` → PARTIALLY IN-HOUSE ·
`received=10,000` → IN-HOUSE

---

## 5. Client ko demo kaise dikhana hai (ye chaaro sach me chalte hain)

### Demo 1 — Purchase installment receiving
1. **Purchase Orders** page kholo → `PO-2295` dekho: Ordered 6,200 · Received 4,000 · Remaining 2,200
2. PO number pe click karo → **Receiving History** dikhao (2 installment, running balance)
3. **Receive** dabao → pehle **9999** daal ke dikhao — **laal error** aata hai aur button disable
4. Ab **2,200** daalo → Confirm
5. **Result:** Received 6,200 · Remaining 0 · Status `Fully Received` · **stock 18,400 → 20,600** · toast

### Demo 2 — Job work partial return
1. **Job Work** page → `JW-0771`: Sent 36,000 · Returned 29,800 · With Vendor 6,200 ·
   Location `PARTIALLY IN-HOUSE`
2. **Receive** dabao → **4,000** daalo → Confirm
3. **Result:** Returned 33,800 · With Vendor 2,200 ·
   Location *33,800 in-house / 2,200 at Anand Stitching Unit*

### Demo 3 — Baaki maal wapas aana
1. Usi challan pe **Receive** → **2,200** daalo → Confirm
2. **Result:** With Vendor **0** · Location **IN-HOUSE** · Factory · Status **Received** ·
   completion **100%**

### Demo 4 — Specification sheet
1. **Sample Development** → `SMP-317` (Approved) pe **Generate Sheet** dabao →
   pura professional document preview khulta hai → **Print / Save as PDF**
2. Ya **Upload Specification** se ek PDF/DOCX upload karo
3. **Result:** file name, type, version, uploader, date dikhta hai · success toast ·
   aur wahi document **Order Detail** page pe bhi View/Download ke saath aa jata hai
4. Galat file (.txt) upload karke dikhao — reject ho jati hai

**Bonus:** `#gate` page pe jao — ek hi jagah saara pending maal (purchase + job work return)
dikh jayega jo gate verification ka wait kar raha hai.

---

## 6. Demo me kya chal raha hai vs kya backend me banega

**Sach me kaam kar raha hai**
- Saare 17 screen, routing, deep link, breadcrumb
- **Material Planning calculator** — asli BOM calculation
- **Gate entry ka pura maths** — total received, remaining, over-receiving validation
- **Installment receiving** — PO aur job work dono me, unlimited partial receipt
- **Location tracking** — OUTSOURCED / PARTIALLY IN-HOUSE / IN-HOUSE, quantity se derived
- **Stock update** — sirf gate entry confirm hone pe
- **Specification sheet** — generate, browser print, upload (PDF/DOC/DOCX), version, view, download, replace
- **Order Control Tower** — 12 gate, sab live
- **Movement ledger aur timeline** — receipts/returns se hi bante hain
- Table search + filter chip, sidebar collapse, light/dark theme, chart, modal, toast, responsive
- **Self-test — 26 assertion, sab pass** (`index.html?selftest` khol ke console dekho)

**Backend phase me banega**
- Data save karna — refresh ke baad state reset ho jati hai
- Asli login aur role permission lagu karna
- Asli PDF generation (abhi browser print hai), GST / e-invoice API
- Email / WhatsApp, file upload server pe rakhna
- Barcode / QR carton aur challan pe, bank reconciliation
- Audit log — kisne kab kya badla

**Upload ke baare me ek baat:** file browser ki memory me rehti hai (blob URL), aur sirf
uski detail localStorage me save hoti hai. Isliye session band karke dobara kholo to file ka
record dikhega lekin view karne ke liye dobara upload karna padega — kyunki asli PDF
localStorage ki 5 MB limit se bahar chala jata hai.

---

## 7. Design system

- **Colour palette** (Star Admin 2 Pro): orange `#F29F67`, charcoal `#1E1E2C`,
  blue `#3B8FF3`, teal `#34B1AA`, gold `#E0B50F`. Background warm grey `#F6F4F1`.
  Pura dark theme bhi hai.
- **Font:** heading aur bade number **Roboto Slab**, baaki UI **Outfit**.
- **Currency:** Indian format — ₹ ke saath lakh/crore.
- **Naye status pill** (purani hi styling use hui hai, naya visual language nahi banaya):
  - Material: In-house · Outsourced · In Transit · Partially In-house · Fully Received · Shortage · Mixed
  - Job Work: Draft · Sent to Vendor · In Process · Partially Received · Received · Overdue
  - Gate Entry: Awaiting Verification · Verified · Partially Received · Fully Received · Rejected
  - Production: In-house · Outsourced · Partially Received · Completed · Blocked
- **Naye component** (purane design se match karte hue): quantity verification strip,
  physical/reserved/free strip, Order Control Tower grid, location chip,
  specification document layout, movement timeline amount chip.
- **Zero dependency** — koi framework nahi, koi build step nahi, sab chart haath ke SVG hain.

---

*Ye demo client review ke liye hai. Layout, workflow aur terminology sab change ho sakta hai —
ye final specification nahi, baat shuru karne ke liye hai.*
