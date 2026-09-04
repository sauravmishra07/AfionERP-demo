# 🎯 MEETING GUIDE — Afion International ERP Demo
### Aaj ki meeting me kya bolna hai, kaise dikhana hai — step by step

Ye file meeting ke waqt saamne rakho. Isme sab kuch hai: opening line se le kar
client ke sawaalon ke jawab tak. **Bold** wali cheezein zaroor bolni hain.

---

## 1. MEETING SE PEHLE — 5 minute ki taiyari ✅

1. `index.html` **double-click karke pehle se khol lo** — meeting me file dhoondhte hue
   time waste nahi karna.
2. Ek baar **Ctrl + F5** (hard refresh) maar do — fresh state mil jayegi.
3. **Internet on rakho** — fonts Google se aate hain (net na ho to bhi chalega,
   bas font thoda alag dikhega).
4. Apne desktop pe **ek koi bhi PDF file ready rakho** — specification upload
   demo ke liye chahiye hogi (koi bhi PDF chalegi).
5. Browser **zoom 100%** rakho, aur laptop projector pe ho to **light theme** rakho
   (dark theme baad me dikhana — wo alag se impress karta hai).
6. Ye guide **phone pe ya print karke** saath rakho.

**Ek line yaad rakho — poori meeting ka core message:**
> **"Is system me aap kabhi ye nahi poochhoge ki mera maal kahan hai —
> system khud batayega."**

---

## 2. OPENING — pehle 60 second me kya bolna hai 🎤

Software kholne se PEHLE ye bolo:

> "Sir, aapka business sample se shuru hota hai aur payment pe khatam —
> beech me material kabhi factory me hota hai, kabhi dyeing wale ke paas,
> kabhi printing wale ke paas. Aaj jo system main dikhaunga, usme aap
> **kisi bhi waqt, kisi bhi order ka, ek-ek meter ka hisaab** ek screen pe
> dekh paoge — kitna aaya, kitna gaya, kitna kis vendor ke paas pada hai."

Phir file kholo aur bolo:

> "Aur ye poora system **ek single file** hai — koi server nahi, koi installation
> nahi. Aapke browser me chal raha hai. Final version isi design ka hoga,
> backend ke saath."

---

## 3. SOFTWARE KA OVERVIEW — 2 minute me 📋

Dashboard khula hoga. Sidebar ki taraf ishara karke bolo:

> "Aapke business ke **16 module** hain, 6 group me:"

| Group | Module | Ek line me kya hai |
|---|---|---|
| **Merchandising** | Dashboard, Sample Development, Orders | Sample se order tak |
| **Materials** | Stock, Material Planning, Purchase Orders, Accessories | Kapda, dhaaga, button — sab ka hisaab |
| **Production** | Vendors, Job Work, Production Floor | Andar ka aur bahar ka kaam |
| **Receiving** | **Gate Entry** ⭐ | Gate man ka module — bina iske stock nahi badhta |
| **Export & Finance** | Packing, Dispatch, Payments | Carton se le kar LC/T-T tak |
| **System** | Reports, Users & Settings | Report aur role-wise access |

**Sidebar collapse dikha do** (top-left panel icon) — "Jagah chahiye to sidebar
sirf icons ban jata hai." *(chhota wow moment hai)*

---

## 4. DEMO KA RECOMMENDED ORDER — ek kahani ki tarah dikhao 📖

**Sabse badi tip:** page by page mat ghoomo. **Ek order ki kahani sunao** —
order `AFI-1042` (Zara Home ka Oxford Shirt, 12,000 pieces). Har page us kahani
ka agla chapter hai. Client story me bandh jayega.

Kahani ka flow:
```
Dashboard (30 sec nazar)
  → Sample Development (sample se shuru hua)
  → Specification Sheet (approve hua, document bana)     ← LIVE DEMO 1
  → Orders + Order Detail (order bana, Control Tower)
  → Material Planning (kitna kapda lagega — calculator)   ← LIVE DEMO 2
  → Stock (kya hai, kya nahi)
  → Purchase Orders (jo nahi tha wo mangaya)
  → Gate Entry (maal aaya, gate man ne check kiya)        ← LIVE DEMO 3 ⭐
  → Job Work (dyeing/printing bahar gaya)                  ← LIVE DEMO 4 ⭐
  → Production (cutting/stitching/finishing)
  → Packing → Dispatch → Payments (closing)
  → Reports + Settings (30 sec)
  → Dark mode + mobile (finishing touch)
```

Ab neeche har stop pe kya bolna hai.

---

## 5. PAGE-BY-PAGE — kya dikhana, kya bolna 🗣️

### 5.1 Dashboard — 1 minute
**Dikhao:** Hero banner, 8 KPI cards, "Needs Your Action" list.

**Bolo:**
> "Subah factory aake malik ye ek screen dekhega — ₹9.8 crore ka live order book,
> kitne piece production me hain, kitna material vendor ke paas bahar hai,
> kitna payment aana baaki hai."

**Zaroor dikhao — "Needs Your Action" list:**
> "Ye list system **khud banata hai** — kisi ne type nahi ki. Viscose out of
> stock hai to yahan khud aa gaya. PO adhoora received hai to khud aa gaya.
> Job work late hai to khud aa gaya. **Aur har alert pe click karo to seedha
> us page pe pahunch jaoge jahan action lena hai.**" *(ek pe click karke dikhao)*

Donut chart pe **hover** karke dikhao — beech ka number badal jata hai.

### 5.2 Sample Development — 2 minute
**Bolo:**
> "Aapka kaam sample se shuru hota hai. Ek style ke 3-4 sample bante hain,
> buyer ko jaate hain, comments aate hain, revision hota hai — ye poora
> ping-pong yahan record hota hai."

**Dikhao:** Kisi card ki round-by-round timeline —
> "Dekho — Round 1 bheja, buyer ne bola sleeve 2cm badhao. Round 2 me fit
> approve, colour halka maanga. Round 3 review me hai. **Poori history,
> kuch bhi kagaz pe nahi.**"

**Rule batao:** "Order sirf **approved** sample se ban sakta hai — system
galti hone hi nahi deta."

### 5.3 ⭐ LIVE DEMO 1 — Specification Sheet (2 minute)
`SMP-317` (H&M Corduroy Overshirt — Approved wala card) pe jao:

1. **"Generate Sheet"** dabao → professional document khulta hai
   > "Approve hote hi ek click me **specification sheet** ban gayi — buyer,
   > style, fabric, colour, size breakdown, accessories, buyer ke saare
   > comments, approval date — sab sample ke data se khud aaya. **Print /
   > Save as PDF** dabao aur buyer ko bhej do."
2. Modal band karo, **"Upload Specification"** dabao → apni ready PDF choose karo
   > "Aur agar buyer ne apni signed copy bheji hai to wo bhi upload ho jati
   > hai — dekho, file ka naam, version v1, kisne kab upload kiya. Dobara
   > upload karoge to khud v2 ban jayega."
3. **"Convert to Order"** dabao —
   > "Aur ab dekho sabse badi cheez — order banate waqt **buyer, style, fabric,
   > colour, sizes, accessories, spec sheet — sab khud bhar gaya.** Aapko sirf
   > quantity, rate aur date daalni hai. **Dobara typing = zero. Galti = zero.**"
   *(Create Order dabao — toast aayega)*

### 5.4 Orders + Order Detail — 2 minute
Orders page pe stage-wise **filter chips** dikhao (Cutting, Stitching…).
Phir `AFI-1042` pe click karo — **Order Detail** khulega.

**Sabse pehle Order Control Tower dikhao:**
> "Ye hai **Order Control Tower** — is order ke 12 checkpoints ek nazar me.
> Sample ✓, Specification ✓, Order ✓, Material me kitni line short hai,
> procurement me kitna pending, job work me kitna vendor ke paas,
> production kahan tak pahunchi... aur dekho — **Packing BLOCKED dikha raha
> hai kyunki BOPP tape short hai.** Ye sab system khud calculate karta hai."

**Phir Material & Process Movement table:**
> "Aur ye table meeting ka sabse important slide hai — har material aur har
> process ka: kitna chahiye, **kitna factory me hai, kitna vendor ke paas hai,**
> kaunse vendor ke paas hai. Ye sawaal ab kisi ko phone karke nahi poochhna."

Neeche **Material Movement Timeline** bhi scroll karke dikhao — "+5,000 aaya,
−6,200 dyeing gaya, +4,000 wapas aaya — maal ki poori kundli."

### 5.5 ⭐ LIVE DEMO 2 — Material Planning (1.5 minute)
> "Ab magic dekho. Aapke paas naya order aaya 12,000 piece ka. Kitna kapda
> lagega? Kitne button? Kitna dhaaga?"

**Karo:** Quantity field me `12000` ki jagah dheere-dheere `20000` type karo —
table har keystroke pe **live update** hota hai.

> "Har material ki per-piece consumption tech pack se set hai — wastage ke
> saath. Quantity badlo, poora requirement, shortage aur **kharcha turant
> update.** Jo cheez short hai uske liye **ek click me PO** ban jata hai."

### 5.6 Stock & Inventory — 1.5 minute
**Bolo:**
> "Stock me teen number alag-alag dikhte hain — **Physical** (godown me kitna
> hai), **Reserved** (order ke liye block), aur **Free**. Aur do naye:
> **At Vendor** — jo job work pe bahar hai, aur **On Order** — jo PO pe hai
> lekin abhi gate se andar nahi aaya. **Ye dono stock me count NAHI hote** —
> isi wajah se aapko kabhi galat bharosa nahi hoga ki maal hai."

Kisi material ke naam pe click karo → **Movement Ledger** khulta hai:
> "Har material ki history — kab aaya, kab job work pe gaya, kab wapas aaya."

### 5.7 Purchase Orders — 1 minute
> "Har PO me teen column — **Ordered, Received, Remaining.** Supplier ne
> 6,200 meter ka order liya aur 2 truck me 4,000 bheja? System ko pata hai
> 2,200 aana baaki hai."

`PO-2295` pe click karo → **Receiving History** dikhao:
> "Har installment ki alag entry — GRN number, date, kitna aaya, kitna bacha."

### 5.8 ⭐ LIVE DEMO 3 — GATE ENTRY (3 minute — SABSE IMPORTANT DEMO)
Sidebar me **Gate Entry** kholo.

**Pehle concept bolo:**
> "Ye module aapke **gate man** ke liye hai. Iska rule simple hai —
> **jab tak gate pe entry confirm nahi hoti, stock me kuch nahi badhta.**
> Truck aaya, gate man ne gina, tab system maanega."

**Ab live karo — dhyan se, exact ye numbers:**
1. `PO-2295` wali row pe **"Verify & Receive"** dabao
2. Form dikhao — vehicle number, driver, challan, invoice, inspection —
   > "Gate man ye sab bharta hai."
3. Quantity me **`9999` daalo** — 🔴 **laal error aayega:**
   *"Cannot receive 9,999. Only 2,200 units are pending"* — aur Confirm
   button **disable** ho jayega.
   > "Dekha? Supplier zyada maal bhej ke billing nahi kar sakta.
   > **System over-receiving hone hi nahi deta.**"
4. Ab **`2200` daalo** — panel live dikhayega: Ordered 6,200 · Previously
   Received 4,000 · Current 2,200 · Total 6,200 · **Remaining 0**
5. **Confirm Gate Entry** dabao
6. **Result bolo:**
   > "Ek click me: GRN ban gaya, **stock 18,400 se 20,600 ho gaya**, PO
   > **Fully Received** ho gaya, ledger me entry chali gayi. Ye sab ek
   > saath, ek jagah se."
7. Purchase Orders me wapas jaake dikhao — PO-2295 ab green `Fully Received`.

### 5.9 ⭐ LIVE DEMO 4 — Job Work + Location Tracking (3 minute)
**Job Work** page kholo.

**Concept bolo:**
> "Aapka sabse bada headache — dyeing, printing, cutting bahar hota hai.
> Maal factory se nikla to kahan gaya? Is system me har challan ke saamne
> **Location** likhi hai — aur ye location koi type nahi karta,
> **quantity se khud calculate hoti hai:**
> kuch wapas nahi aaya → OUTSOURCED. Thoda aaya → PARTIALLY IN-HOUSE.
> Pura aaya → IN-HOUSE. Simple."

Table me dikhao — `JW-0775` (Kalpana Printers) pure `OUTSOURCED`,
`JW-0773` (Shakti Dyeing) me *4,000 in-house / 2,200 at vendor*.

**Accessories bhi:** `JW-0777` dikhao —
> "Sirf kapda nahi — hang tags bhi printing ke liye bahar gaye hain.
> 10,000 bheje, 6,000 aaye, 4,000 vendor ke paas. Button, label, lace —
> sab isi tarah track hota hai."

**Ab live karo — `JW-0771` (Anand Stitching Unit):**
1. Row dikhao: Sent 36,000 · Returned 29,800 · **With Vendor 6,200**
2. **"Receive"** dabao → quantity **`4000`** → Confirm
   > "4,000 wapas aaye. Ab dekho — location khud badal gayi:
   > **33,800 in-house / 2,200 at vendor** — PARTIALLY IN-HOUSE."
3. Phir se **"Receive"** → **`2200`** → Confirm
   > "Aur jaise hi aakhri lot aaya — **IN-HOUSE. Factory. Received. 100%.**
   > Challan apne aap complete. Koi register nahi, koi phone call nahi."

### 5.10 Production Floor — 1.5 minute
> "Production me bhi wahi sach — har stage **in-house ya outsourced** ho
> sakti hai. Dekho AFI-1042: **Cutting OUTSOURCED hai** Precision Cutting ke
> paas — 12,000 me se 8,000 aa gaye, 4,000 pending. **Stitching IN-HOUSE**
> hai — Line 3-4 pe 7,400 ho gaye. **Finishing phir OUTSOURCED** hogi.
> Har card pe execution type, vendor, quantity, location — sab hai."

Neeche **line-wise table** bhi dikhao — planned vs actual, efficiency,
idle lines reason ke saath.

### 5.11 Packing — 45 second
> "Packing se pehle system khud check karta hai — carton, poly bag, tape,
> silica gel. Dekho **BOPP tape 60 roll short hai — isliye Reorder Now laal
> me hai, aur isi wajah se Order Detail me Packing BLOCKED dikha tha.**
> Pages aapas me jude hue hain."

### 5.12 Dispatch — 1 minute
> "Dispatch pe invoice, packing list, e-way bill, delivery challan, COO —
> **sab order ke data se ek saath generate** hote hain, dobara typing nahi.
> Export **By Air ya By Sea** — dono track hote hain, container seal se le
> kar buyer ke warehouse tak ki timeline ke saath."

### 5.13 Payments — 1 minute
> "Payment do tarah se — **Letter of Credit ya T/T.** Har invoice ke saamne
> kitna aaya, kitna baaki. LC ki poori milestone timeline hai — LC aaya,
> amendment hua, documents bank me negotiate hue, payment credit hua.
> Aur ek kaam ka number — **LC me average 58 din lagte hain, T/T me 22** —
> ye system khud nikalta hai."

### 5.14 Reports + Settings — 45 second
> "Management ke liye 7 standard report — order status, material consumption
> vs standard, job work pending register, production efficiency, stock ageing,
> export realisation, buyer profitability. Aur Settings me **role-wise access**
> — store manager ko sirf stock dikhega, accounts ko sirf payment."

### 5.15 Finishing touch — 30 second
1. **Dark mode** toggle dabao — *"Raat ki shift ke liye."*
2. Browser chhota karke **mobile view** dikhao — *"Owner phone pe bhi dekh sakta hai."*

---

## 6. YE 5 LINES KAHIN BHI CHIPKA DO — killer points 💥

Jab bhi mauka mile, ye baatein repeat karo:

1. **"Status koi type nahi karta — quantity se khud calculate hota hai."**
   (10,000 gaya, 4,000 aaya → system khud bolega PARTIALLY IN-HOUSE)
2. **"Gate entry ke bina stock nahi badhta"** — gate man verify karega,
   tabhi system maanega. Over-receiving impossible.
3. **"Har cheez Order ID se judi hai"** — sample, spec, PO, challan, carton,
   invoice, payment — ek order number daalo, poori kahani nikal aayegi.
4. **"Dobara typing zero"** — sample se order, order se invoice — data aage
   behta hai, koi re-type nahi karta.
5. **"Installment ka hisaab automatic"** — 3 truck me maal aaye ya 5 lot me
   job work wapas aaye — har baar ka GRN, har baar ka balance.

---

## 7. CLIENT KE EXPECTED SAWAAL + JAWAB 🙋

**Q: "Ye data save hota hai? Refresh karo to?"**
> "Sir, ye **design demo** hai — aap approve karoge uske baad backend banega
> jisme sab kuch database me save hoga, refresh ka koi sawaal hi nahi.
> Aaj ka goal hai ki aap **screens aur working confirm** kar do."

**Q: "PDF asli banti hai?"**
> "Demo me browser ka print-to-PDF hai. Final version me proper PDF generation
> hogi — invoice, packing list, e-way bill — aapke letterhead ke saath."

**Q: "Hamara process thoda alag hai / ye field change karni hai"**
> "Bilkul isi liye demo pehle dikhaya hai — **jo bhi field, jo bhi stage
> aapke process me alag hai, wo customize hoga.** Aap batao, hum banayenge."
> *(Notebook me note karo — ye requirement gathering ka gold hai)*

**Q: "Kitne log chala payenge? Alag-alag access?"**
> "Haan — Settings me dikhaya tha. Role-wise access hoga: gate man ko sirf
> gate entry, store wale ko stock, accounts ko payment. Malik ko sab."

**Q: "Mobile pe chalega?"**
> "Abhi dikha deta hoon" — *browser chhota karke dikha do.* "Final version
> browser-based hoga, to phone, tablet, computer — sab pe."

**Q: "Barcode/QR, WhatsApp, Tally integration?"**
> "Backend phase me possible hai — carton pe barcode, challan pe QR, buyer
> ko WhatsApp pe invoice. Priority aap decide karoge."

**Q: "Kitna time lagega / kitna kharcha?"**
> *(Apne hisaab se — lekin structure ye rakho:)* "Design aapke saamne hai.
> Backend module-wise banega — pehle stock + gate + PO, phir job work,
> phir dispatch-payment. Har phase me aapko chalta hua system milta rahega."

---

## 8. KYA NAHI KARNA — dhyan rakhna ⚠️

- **Selftest ya code ki baat mat karo** — client ko developer wali cheezein
  boring lagti hain.
- **Refresh mat maaro live demo ke beech me** — receive kiya hua data wapas
  reset ho jayega (demo hai). Agar galti se ho jaye to bolo "chalo phir se
  dikhata hoon" aur dobara kar do — 10 second lagta hai.
- **Har page mat kholo** agar time kam hai — Section 5 ka order follow karo,
  aur time bache to hi Accessories/Vendors detail me jao.
- **Fake promise mat karo** — jo demo me nahi hai (email, barcode, asli PDF)
  usko "backend phase me" bolo, "abhi hai" mat bolo.
- File **band karke dobara kholna pade** to spec sheet wali uploaded file ka
  record dikhega lekin file dobara upload karni padegi — isliye upload demo
  meeting me hi fresh karo.

---

## 9. TIME KE HISAAB SE PLAN ⏱️

**Agar 10 minute mile:**
Dashboard (1) → Sample + Spec Demo (2) → Order Detail Control Tower (2) →
Gate Entry Demo (3) → Job Work Demo (2). Bas. Ye 5 cheezein hi deal karati hain.

**Agar 30 minute mile:**
Section 5 ka poora flow, aaram se, har live demo ke saath.

**Agar 5 minute mile (elevator version):**
Order Detail kholo → Control Tower + Material Movement table dikhao → bolo:
> "Sir, ye ek screen aapke poore business ka X-ray hai — sample se payment
> tak, aur maal ka ek-ek meter kahan hai. Baaki 16 screens isko feed karti
> hain. Poora dekhne ke liye ek baithak chahiye."

---

## 10. CLOSING — meeting ka antim shot 🏁

> "Sir, aaj jo dikhaya wo **design aur working ka blueprint** hai — aapke
> process ke hisaab se bana hai: sampling ka revision loop, gate man ka
> verification, job work ka installment, LC/T-T — sab.
>
> Ab agla step: aap batao **kaunsi cheez aapke process se alag hai** — hum
> use adjust karenge. Uske baad backend development shuru — aur pehle mahine
> se hi aapko chalta hua system milna start ho jayega.
>
> **Ek baar phir wahi baat — is system ke baad aap kabhi nahi poochhoge ki
> 'mera maal kahan hai.' System khud batayega.**"

---

### Quick reference card (meeting me haath ke paas rakho)

| Demo | Kahan | Kya daalna | Kya hoga |
|---|---|---|---|
| Spec generate | Samples → SMP-317 → Generate Sheet | — | Document preview + print |
| Spec upload | Samples → SMP-317 → Upload | Koi PDF | v1 record + toast |
| Error dikhana | Gate Entry → PO-2295 → Verify | **9999** | 🔴 Laal error, button band |
| PO receive | Wahi form | **2200** | Fully Received, stock +2,200 |
| JW partial | Job Work → JW-0771 → Receive | **4000** | PARTIALLY IN-HOUSE |
| JW complete | Wahi challan phir se | **2200** | IN-HOUSE · Factory · 100% |

**All the best! 🚀**
