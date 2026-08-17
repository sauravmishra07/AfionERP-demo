# -*- coding: utf-8 -*-
"""Generate workflow-diagram.svg — purpose-built, no foreignObject, renders as <img> anywhere."""
import io, textwrap

C = dict(bg="#ffffff", ink="#1e1e2c", muted="#6f707f", faint="#a2a3b0",
         line="#c9c3ba", card="#faf8f5", border="#eae6df",
         orange="#f29f67", orange_d="#e0813f", orange_s="#fdeee2",
         teal="#34b1aa", teal_s="#e2f5f3", blue="#3b8ff3", blue_s="#e8f2fe",
         gold="#e0b50f", gold_s="#faf3d6", red="#c02b3f", red_s="#fdebee",
         purple="#52527a", purple_s="#ececf4")

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

# kind: step | dec (decision) | loop | gate (quantity changes) | note
PHASES = [
 ("PHASE 1", "SAMPLING", C["purple"], [
   ("1",  "Buyer enquiry / tech pack received",                    "Sample Development", "step"),
   ("2",  "Sample request created (type, pcs, fabric, colourways)","Sample Development", "step"),
   ("3",  "Pattern making → sample stitched",                 "Sample Development", "step"),
   ("4",  "Sample sent to client",                                 "Sample Development", "step"),
   ("5",  "CLIENT REVIEW — changes / reject / approve?",      "Sample Development", "dec"),
   ("",   "Changes → log comment → new round ↺ back to step 4",
                                                                   "Sample Development", "loop"),
   ("6",  "PP sample APPROVED ✓",                             "Sample Development", "step"),
   ("7",  "SPECIFICATION SHEET — generate / print PDF / upload PDF-DOC-DOCX / view / download / replace (v1→v2)",
                                                                   "Sample Development", "gate"),
   ("8",  "Convert to Order — client, brand, style, sample no, revision, description, fabric, colour, size, accessories, spec ref all carried over",
                                                                   "Sample Development", "step"),
 ]),
 ("PHASE 2", "ORDER CREATION", C["orange_d"], [
   ("9",  "Commercial terms entered — order qty, cutting qty, ship date, payment terms, mode, priority, size breakdown",
                                                                   "Orders", "step"),
   ("10", "ORDER CONFIRMED — appears in register",            "Orders", "step"),
   ("11", "Order Detail opens — lifecycle stepper, Control Tower (12 gates), BOM, movement panel, movement timeline, source sample + spec sheet",
                                                                   "Order Detail", "step"),
 ]),
 ("PHASE 3", "MATERIAL PLANNING & STOCK", C["blue"], [
   ("12", "BOM explosion — Required = Per Piece × Qty × (1 + Wastage%)",
                                                                   "Material Planning", "gate"),
   ("13", "Stock check — Free = Physical − Reserved; also At Vendor and On Order (neither is in stock)",
                                                                   "Stock & Inventory", "gate"),
   ("14", "MATERIAL AVAILABLE?",                                   "Material Planning", "dec"),
   ("",   "YES → material reserved against the order → jump to PHASE 6",
                                                                   "Stock & Inventory", "loop"),
   ("15", "NO → Shortage = Required − Free Stock (min 0)","Material Planning", "gate"),
   ("16", "Order Stock / purchase requirement raised from any row", "Stock & Inventory", "step"),
 ]),
 ("PHASE 4", "PROCUREMENT → GATE → STOCK", C["gold"], [
   ("17", "Purchase Order created (supplier, material, qty, rate, delivery, terms)",
                                                                   "Purchase Orders", "step"),
   ("18", "PO status Ordered → In Transit. Received = 0, Remaining = Ordered",
                                                                   "Purchase Orders", "gate"),
   ("19", "Material arrives at the factory gate",                  "—", "step"),
   ("20", "GATE MAN VERIFICATION — vehicle, driver, delivery challan, supplier invoice, inspection, received by",
                                                                   "Gate Entry", "step"),
   ("21", "Live calc — Total Received = Previous + Current; Remaining = Ordered − Total Received",
                                                                   "Gate Entry", "gate"),
   ("22", "IS RECEIPT WITHIN THE PENDING BALANCE?",                "Gate Entry", "dec"),
   ("",   "NO → red error, Confirm disabled, nothing updates ↺ re-enter quantity",
                                                                   "Gate Entry", "loop"),
   ("23", "YES → CONFIRM: GRN generated · STOCK INCREASES · PO received ↑ · remaining ↓ · ledger entry · order status updates",
                                                                   "Gate Entry → Stock", "gate"),
   ("24", "FULLY RECEIVED OR PARTIAL?",                            "Purchase Orders", "dec"),
   ("",   "Partial → Partially Received, PO stays open ↺ back to step 19 (unlimited installments)",
                                                                   "Purchase Orders", "loop"),
   ("25", "Fully Received ✓",                                 "Purchase Orders", "step"),
 ]),
 ("PHASE 5", "ACCESSORIES", C["teal"], [
   ("26", "Per-order accessory requirement (buttons, labels, tags, laces, zips, thread)",
                                                                   "Accessories", "step"),
   ("27", "ACCESSORY IN STOCK?",                                   "Accessories", "dec"),
   ("",   "NO → shortfall → raise PO ↺ PHASE 4",   "Accessories", "loop"),
   ("28", "ANY PROCESS NEEDED ON THE ACCESSORY?",                  "Accessories", "dec"),
   ("",   "YES (e.g. tag printing) ↺ PHASE 6 — accessories outsource through the same engine",
                                                                   "Job Work", "loop"),
 ]),
 ("PHASE 6", "JOB WORK / OUTSOURCING", C["purple"], [
   ("29", "Process + vendor selected from vendor master — printing, dyeing, softening, washing, embroidery, cutting, stitching, finishing, other",
                                                                   "Vendors", "step"),
   ("30", "Job work challan issued (material, qty, rate, issue date, expected return)",
                                                                   "Job Work", "step"),
   ("31", "Material LEAVES the factory → OUTSOURCED. Vendor Pending = Sent − Total Returned. Not in physical stock.",
                                                                   "Job Work", "gate"),
   ("32", "Vendor processes the material",                         "—", "step"),
   ("33", "Material returns → JOB WORK RETURN gate entry (vendor challan, vehicle, received by)",
                                                                   "Gate Entry", "step"),
   ("34", "IS RETURN WITHIN VENDOR PENDING?",                      "Gate Entry", "dec"),
   ("",   "NO → error, Confirm blocked ↺ re-enter",       "Gate Entry", "loop"),
   ("35", "Stock updated · ledger entry · order status updated",
                                                                   "Gate Entry → Stock", "gate"),
   ("36", "LOCATION IS NOW DERIVED FROM QUANTITY",                 "Job Work", "dec"),
   ("",   "0 back → OUTSOURCED (at vendor)",                  "Job Work", "loop"),
   ("",   "part back → PARTIALLY IN-HOUSE (“8,000 in-house / 10,000 at Shakti Dyeing”) ↺ back to step 32",
                                                                   "Job Work", "loop"),
   ("37", "all back → IN-HOUSE · Factory · Received ✓",
                                                                   "Job Work", "step"),
 ]),
 ("PHASE 7", "PRODUCTION", C["orange_d"], [
   ("38", "EXECUTION TYPE PER STAGE — IN-HOUSE or OUTSOURCED?","Production Floor", "dec"),
   ("",   "Outsourced ↺ the whole PHASE 6 loop runs for that stage",
                                                                   "Production + Job Work", "loop"),
   ("39", "CUTTING — planned / completed / pending = planned − completed",
                                                                   "Production Floor", "gate"),
   ("40", "STITCHING — in-house line or outsourced unit",      "Production Floor", "step"),
   ("41", "FINISHING — in-house line or outsourced unit",      "Production Floor", "step"),
   ("42", "Daily output logged per line (output, rejection, manpower, supervisor)",
                                                                   "Production Floor", "step"),
   ("43", "QC / DHU check — defects per 100 units",           "Production Floor", "step"),
 ]),
 ("PHASE 8", "PACKING", C["gold"], [
   ("44", "Packing material check — cartons, poly bags, BOPP tape, silica gel, corner protectors, stickers. Balance = In Stock − Required",
                                                                   "Packing & Cartons", "gate"),
   ("45", "IS PACKING MATERIAL SUFFICIENT?",                       "Packing & Cartons", "dec"),
   ("",   "NO → Reorder Now ↺ PHASE 4, and Control Tower shows Packing = BLOCKED",
                                                                   "Packing / Order Detail", "loop"),
   ("46", "Carton plan — pack ratio, pcs per carton, total cartons",
                                                                   "Packing & Cartons", "step"),
   ("47", "Packing list generated",                                "Packing & Cartons", "step"),
 ]),
 ("PHASE 9", "DISPATCH & EXPORT DOCUMENTS", C["blue"], [
   ("48", "Export invoice created (incoterm FOB/CIF/CNF/EXW, ports, cartons, weight, value)",
                                                                   "Dispatch", "step"),
   ("49", "Documents generated together — commercial invoice, packing list, e-way bill, delivery challan, COO, GSP Form A",
                                                                   "Dispatch", "step"),
   ("50", "BY AIR OR BY SEA?",                                     "Dispatch", "dec"),
   ("",   "Air → AWB (DEL → Manchester) · Sea → BL (Nhava Sheva / Mundra → Antwerp)",
                                                                   "Dispatch", "loop"),
   ("51", "Factory stuffing → customs clearance → shipped on board → in transit → delivered",
                                                                   "Dispatch", "step"),
 ]),
 ("PHASE 10", "PAYMENT & CLOSE", C["teal"], [
   ("52", "PAYMENT METHOD — LC OR T/T?",                      "Payments", "dec"),
   ("",   "LC → received & checked → amendment → docs prepared → negotiated at bank → credited",
                                                                   "Payments", "loop"),
   ("",   "T/T → 30% advance + 70% balance",                  "Payments", "loop"),
   ("53", "Receipt recorded (amount, FX rate, bank, BRC no, charges)","Payments", "step"),
   ("54", "Payment Pending = Invoice Amount − Amount Received","Payments", "gate"),
   ("",   "Partial ↺ back to step 53",                        "Payments", "loop"),
   ("55", "ORDER CLOSED — all 12 Control Tower gates green ✓",
                                                                   "Orders / Order Detail", "step"),
 ]),
]

ALWAYS = [
 ("Order Control Tower — 12 live gates",              "Order Detail"),
 ("Material & Process Movement — required / in-house / outsourced / pending / location", "Order Detail"),
 ("Material Movement Timeline — physical in/out",     "Order Detail"),
 ("Quantity Ledger — opening → receipt → issue → return → closing", "Stock → Ledger"),
 ("Gate Register — every verified entry",             "Gate Entry"),
 ("Dashboard KPIs + derived alerts",                       "Dashboard"),
 ("Reports — 7 standard reports + charts",            "Reports"),
 ("Users, roles, company / IEC / GSTIN setup",             "Users & Settings"),
]

# ---------- layout ----------
COLW, GAP, PAD = 470, 52, 34
NCOL = 3
CHARW = 6.15          # avg char width at 10.5px
LINEH = 14
STEP_PAD = 7

def wrap(text, width_px):
    return textwrap.wrap(text, max(14, int(width_px / CHARW))) or [""]

def step_height(lines):
    return max(26, lines * LINEH + STEP_PAD * 2)

# distribute phases into columns, balancing height
def measure(phase):
    h = 34  # header
    for no, txt, page, kind in phase[3]:
        indent = 30 if kind == "loop" else 40
        h += step_height(len(wrap(txt, COLW - indent - 118))) + 5
    return h + 16

cols = [[], [], []]
heights = [0, 0, 0]
for ph in PHASES:
    i = heights.index(min(heights))
    cols[i].append(ph)
    heights[i] += measure(ph) + 26

# cross-cutting box into the shortest column
extra = 46 + len(ALWAYS) * 30
i = heights.index(min(heights))
heights[i] += extra + 26

TITLE_H = 108
W = PAD * 2 + COLW * NCOL + GAP * (NCOL - 1)
H = TITLE_H + max(heights) + PAD + 26

out = []
A = out.append
A('<?xml version="1.0" encoding="UTF-8"?>')
A('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
  'font-family="Segoe UI,Helvetica,Arial,sans-serif">' % (W, H, W, H))
A('<defs>'
  '<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
  '<path d="M0 0 L10 5 L0 10 z" fill="%s"/></marker>'
  '<marker id="arw" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
  '<path d="M0 0 L10 5 L0 10 z" fill="%s"/></marker>'
  '</defs>' % (C["muted"], C["orange_d"]))
A('<rect width="%d" height="%d" fill="%s"/>' % (W, H, C["bg"]))

# ---- title band ----
A('<rect x="0" y="0" width="%d" height="76" fill="%s"/>' % (W, C["ink"]))
A('<text x="%d" y="34" font-size="21" font-weight="700" fill="#ffffff">'
  'Afion International — Apparel Export ERP</text>' % PAD)
A('<text x="%d" y="56" font-size="13" fill="#b4b5c6">Complete workflow — 55 steps across 10 phases. '
  'The page that owns each step is named in the badge on the right.</text>' % PAD)
A('<text x="%d" y="34" font-size="11.5" font-weight="700" fill="%s" text-anchor="end">'
  'ALWAYS KNOW WHERE THE MATERIAL IS</text>' % (W - PAD, C["orange"]))

# ---- legend ----
lg = [("step", "Process step"), ("dec", "Decision — two paths"),
      ("loop", "Loop / branch — repeats"), ("gate", "Quantity changes here")]
x = PAD
for kind, label in lg:
    if kind == "dec":
        A('<path d="M%d 92 L%d 86 L%d 92 L%d 98 z" fill="%s" stroke="%s"/>'
          % (x + 6, x + 12, x + 18, x + 12, C["gold_s"], C["gold"]))
    elif kind == "loop":
        A('<path d="M%d 96 q6 -10 12 0" stroke="%s" fill="none" stroke-width="1.6" marker-end="url(#arw)"/>' % (x + 5, C["orange_d"]))
    elif kind == "gate":
        A('<rect x="%d" y="87" width="13" height="11" rx="2" fill="%s" stroke="%s"/>' % (x + 5, C["teal_s"], C["teal"]))
    else:
        A('<rect x="%d" y="87" width="13" height="11" rx="2" fill="%s" stroke="%s"/>' % (x + 5, C["card"], C["border"]))
    A('<text x="%d" y="96" font-size="10.5" fill="%s">%s</text>' % (x + 24, C["muted"], esc(label)))
    x += 24 + len(label) * 5.6 + 34

# ---- draw a phase card ----
def draw_phase(x, y, ph):
    tag, name, colour, steps = ph
    # measure
    body = []
    for no, txt, page, kind in steps:
        indent = 30 if kind == "loop" else 40
        lines = wrap(txt, COLW - indent - 118)
        body.append((no, lines, page, kind, indent))
    h = 34 + sum(step_height(len(l)) + 5 for _, l, _, _, _ in body) + 11

    A('<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="%s" stroke="%s"/>'
      % (x, y, COLW, h, C["card"], C["border"]))
    A('<path d="M%d %d h%d a10 10 0 0 1 10 10 v18 h-%d v-18 a10 10 0 0 1 10 -10 z" fill="%s"/>'
      % (x + 10, y, COLW - 20, COLW, colour))
    A('<rect x="%d" y="%d" width="%d" height="12" fill="%s"/>' % (x, y + 16, COLW, colour))
    A('<text x="%d" y="%d" font-size="10.5" font-weight="700" fill="#ffffff" opacity=".85">%s</text>'
      % (x + 12, y + 19, esc(tag)))
    A('<text x="%d" y="%d" font-size="13" font-weight="700" fill="#ffffff">%s</text>'
      % (x + 12 + len(tag) * 6.6 + 12, y + 19.5, esc(name)))

    cy = y + 34
    prev_mid = None
    for no, lines, page, kind, indent in body:
        sh = step_height(len(lines))
        bx, bw = x + indent, COLW - indent - 12
        if kind == "dec":
            fill, stroke = C["gold_s"], C["gold"]
        elif kind == "gate":
            fill, stroke = C["teal_s"], C["teal"]
        elif kind == "loop":
            fill, stroke = "#ffffff", C["orange"]
        else:
            fill, stroke = "#ffffff", C["border"]
        dash = ' stroke-dasharray="4 3"' if kind == "loop" else ""
        A('<rect x="%d" y="%d" width="%d" height="%d" rx="7" fill="%s" stroke="%s"%s/>'
          % (bx, cy, bw, sh, fill, stroke, dash))
        # step number bubble
        if no:
            A('<circle cx="%d" cy="%d" r="11" fill="%s"/>' % (x + 19, cy + sh / 2, C["ink"]))
            A('<text x="%d" y="%d" font-size="10" font-weight="700" fill="#ffffff" text-anchor="middle">%s</text>'
              % (x + 19, cy + sh / 2 + 3.5, no))
        else:
            A('<path d="M%d %d q-7 -8 0 -16" stroke="%s" fill="none" stroke-width="1.7" marker-end="url(#arw)"/>'
              % (x + 20, cy + sh / 2 + 8, C["orange_d"]))
        # text
        ty = cy + STEP_PAD + 10
        for ln in lines:
            weight = "700" if kind == "dec" else "400"
            A('<text x="%d" y="%d" font-size="10.5" font-weight="%s" fill="%s">%s</text>'
              % (bx + 10, ty, weight, C["ink"], esc(ln)))
            ty += LINEH
        # page badge
        if page and page != "—":
            pw = len(page) * 5.5 + 14
            A('<rect x="%d" y="%d" width="%d" height="16" rx="8" fill="%s" stroke="%s"/>'
              % (bx + bw - pw - 8, cy + 6, pw, C["orange_s"], C["orange"]))
            A('<text x="%d" y="%d" font-size="9.3" font-weight="700" fill="%s" text-anchor="middle">%s</text>'
              % (bx + bw - pw / 2 - 8, cy + 17, C["orange_d"], esc(page)))
        # connector
        if prev_mid is not None and kind != "loop":
            A('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.4" marker-end="url(#ar)"/>'
              % (x + 19, prev_mid, x + 19, cy - 2, C["line"]))
        if kind != "loop":
            prev_mid = cy + sh
        cy += sh + 5
    return h

# ---- render columns ----
colx = [PAD + i * (COLW + GAP) for i in range(NCOL)]
coly = [TITLE_H] * NCOL
for ci, col in enumerate(cols):
    for ph in col:
        h = draw_phase(colx[ci], coly[ci], ph)
        coly[ci] += h + 26

# cross-cutting box
i = coly.index(min(coly))
x, y = colx[i], coly[i]
h = 40 + len(ALWAYS) * 30
A('<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="%s" stroke="%s" stroke-dasharray="6 4"/>'
  % (x, y, COLW, h, "#ffffff", C["ink"]))
A('<text x="%d" y="%d" font-size="12.5" font-weight="700" fill="%s">'
  'RUNS ALONGSIDE THE WHOLE PROCESS</text>' % (x + 14, y + 24, C["ink"]))
cy = y + 38
for label, page in ALWAYS:
    lines = wrap(label, COLW - 150)
    A('<text x="%d" y="%d" font-size="10.5" fill="%s">%s</text>' % (x + 14, cy + 11, C["ink"], esc(lines[0])))
    if len(lines) > 1:
        A('<text x="%d" y="%d" font-size="10.5" fill="%s">%s</text>' % (x + 14, cy + 23, C["ink"], esc(lines[1])))
    pw = len(page) * 5.5 + 14
    A('<rect x="%d" y="%d" width="%d" height="16" rx="8" fill="%s" stroke="%s"/>'
      % (x + COLW - pw - 14, cy, pw, C["orange_s"], C["orange"]))
    A('<text x="%d" y="%d" font-size="9.3" font-weight="700" fill="%s" text-anchor="middle">%s</text>'
      % (x + COLW - pw / 2 - 14, cy + 11, C["orange_d"], esc(page)))
    cy += 30

# column flow arrows at the very bottom
A('<text x="%d" y="%d" font-size="10.5" fill="%s">Read down column 1, then column 2, then column 3. '
  'Dashed boxes are branches and loops.</text>' % (PAD, H - 12, C["faint"]))

A('</svg>')

svg = "\n".join(out)
io.open("workflow-diagram.svg", "w", encoding="utf-8").write(svg)
print("written workflow-diagram.svg  %d x %d  (%d KB)" % (W, H, len(svg.encode("utf-8")) / 1024))
