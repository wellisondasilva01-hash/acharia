# Vynel Shop v2 — Design Specification (SPEC ONLY — do not build yet)

> **Status:** Design research + naming + design system. No site was built.
> **Date:** 2026-12-06
> **Audience:** Brazilian women, Shopee affiliate storefront. Mobile-first.
> **Old name rejected:** "Vynel Shop" — colours and fonts rejected by the user.
> **Goal:** trustworthy, elegant, minimalist, clean, desire to buy — inspired by famous stores, without copying any of them.

---

## 1. Recommended name

### ✅ RECOMMENDED: **Acharia**

- **Tagline:** *Achadinhos escolhidos a dedo, para você.*
- **Pronunciation:** a-cha-RI-a. Four syllables, soft, feminine ending in **-ia** (like Maria, Sofia, Júlia).
- **Why it works:**
  1. **It says what the store does, without saying the generic word.** *Acharia* comes from *achar* (to find) — "eu acharia" = "I would find". It evokes *achadinhos* instantly, but it is a proper name, not a generic category word.
  2. **Short, memorable, Portuguese-friendly.** Easy to say, spell and remember on Pinterest, TikTok and WhatsApp. No English word to mispronounce.
  3. **Elegant, not shouty.** It sounds like a boutique / a person's name, not a discount warehouse. That is the whole repositioning: curation, not clearance.
  4. **Distinctive.** A web check on 2026-12-06 for `"Acharia" loja moda achadinhos` returned **no direct identical store** — only unrelated generic "achadinhos" pages. That is the opposite of the other candidates below.
- **Wordmark treatment:** Set in Fraunces 600, sentence case — **Acharia** — navy `#0F2A43`, with a small gold dot or a thin gold underline under the "i" / final "a" only. Never all-caps, never pink, never with a shopping-bag emoji in the logo.
- **Handles to check before launch (not yet verified):** `@acharia`, `acharia.com.br`, INPI trademark search. This spec is a *web-availability screen only*, not a legal clearance.

### Option 2: Lunara — beautiful, but RISKY

- **Why it appeals:** *lua* (moon) + soft ending; feminine, calm, elegant; works well in a serif wordmark.
- **Why NOT recommended:** Collision found 2026-12-06 — **Lunara Moda Feminina** (@lunaramodafeminina_), an online women's fashion store in Uberlândia/MG launched Sep 2026, plus an older inactive "Lunara Lingerie" (Campo Grande/MS). A shopper searching the name would find the other store first. Avoid.

### Option 3: Amora — warm, but CROWDED

- **Why it appeals:** Brazilian fruit, feminine, warm, instantly likeable; easy to remember.
- **Why NOT recommended:** Very crowded. Found 2026-12-06: **Amora Store** (Brás/SP, moda praia, 500k+ followers), **Amora Fashion Moda Feminina LTDA** (Goiânia/GO, active CNPJ), **Amora Boutique** (Baependi/MG), **Amora Doce Lingerie**, plus "AMORA" as a teen brand on Posthaus. The name cannot own a search result.

### Names eliminated in research (do not use)

| Name | Reason eliminated |
|---|---|
| Beluna / BéLuna | Active: Beluna & Beluna Comércio Varejista de Roupas LTDA (São Paulo, CNPJ active since 2022), Beluna Shop (closed 2025), @beluna_moda, @beluna.brand |
| Lumara / The Lumara | Active premium store thelumara.com — dresses ~R$299–399; plus Lumara Moda Feminina LTDA |
| Luarina | Small shop "Luarina" in Lumiar/RJ + CNPJ Luarina (Nova Friburgo/RJ) |
| Achadinhos da Bella / Bela Achada | Direct competitor: achadinhosdabella.com.br — "Olha o que eu achei na Shopee!", 128 achadinhos. Also dozens of "Achadinhos da Kelly / da Lili / da Clau" — the generic word is unownable |
| Vitrine da Lua | Active: Vitrine da Lua Modas LTDA (São José dos Pinhais/PR, active since 2024) |

**Naming rule going forward:** never use a bare generic word (*Achadinhos, Moda, Bella, Amora, Lua*) alone. The brand must be one invented / compound word that can own search, Pinterest and Instagram.

---

## 2. Research — what the famous stores actually do

Sources actually read (search results, 2026-12-06). Hexes below are as reported by those sources, not guessed.

### 2.1 Zara — editorial minimalism, monochrome

- **Palette:** pure black `#000000` / pure white `#FFFFFF` / secondary grey `#757575`; surfaces `#F5F5F5`, borders `#E5E5E5`. No accent colour at all.
- **Typography:** single neutral sans — Helvetica Now Text (fallback Helvetica Neue / Arial), weights 300–400 only, body 11–13px, tight scale. The only serif is the ZARA wordmark itself (high-contrast didone), never used for headings.
- **Layout:** gallery wall — full-bleed editorial photography, 48px section gaps, 0px border-radius everywhere, 1px hairline borders, zero shadows / gradients. Product is the only colour.
- **Trust lesson:** restraint *is* the trust signal. Nothing shouts, so the photography and the price feel honest. Small, quiet type reads as confident, not cheap.
- **What NOT to copy:** 11–13px body text is too small for a Brazilian mobile audience on Shopee-priced products; and pure black/white with no warmth can feel cold for a feminine "achadinhos" store.
- Sources: Refero Styles — Zara design system (styles.refero.design/style/97823ba1-ee1e-489d-aefd-8d72a578669a); PANO — Zara (pano.vasa.works/item/website-styles/zara); ColorPaletteGenerator — Zara (colorpalettegenerator.ai/brands/zara).

### 2.2 COS — gallery minimalism, one sans, generous space

- **Palette:** Pure White `#FFFFFF`, Ink Black `#000000`, Charcoal `#080808` (buttons), Pale Gray `#DADADA` (hairlines). Single reserved accent: Alert Red `#C80000`, used on <2% of pixels.
- **Typography:** one family only — Suisse Intl (fallback Inter), weights 400 / 500 / 700; sizes 12 / 13 / 16 / 35px; positive letter-spacing (0.01em at 12px → 0.04em at 35px) so headlines feel like gallery placards.
- **Layout:** full-bleed, no fixed max-width; section padding up to 135px on desktop; 0px radius; hairline `#DADADA` dividers instead of shadows; outline CTA (black text, 1px black border) vs solid CTA (white on `#080808`).
- **Trust lesson:** one font + one accent + huge whitespace = "we edited this for you". The discipline itself signals curation — exactly what an affiliate storefront needs to not look like a dropshipping catalogue.
- **What to borrow:** the weight ladder (400 body / 500 nav+buttons / 700 headings only), the hairline divider, the "accent used as punctuation, not decoration" rule.
- Sources: Refero Styles — COS (styles.refero.design/style/7922b756-2d0f-4a58-8fa6-39d40264fe66); PANO — COS (pano.vasa.works/item/website-styles/cos).

### 2.3 Everlane — radical transparency, monochrome + one soft accent

- **Palette:** Canvas White `#FFFFFF`, warm off-white `#FAF9F7` / `#F7F7F5`, True Black `#000000`, Charcoal `#333333`, muted text `#767676` / `#8A8A8A`. One soft accent only: Pistachio Wash `#D9E9BB` (promo bar only) and Linen `#C8C0B8` (editorial bands).
- **Typography:** one family — Maison Neue Book (fallback Inter / Arial), 400 mostly, 700 for emphasis; display 32px / 1.2, body 16px / 1.55; uppercase labels with wide tracking (0.033–0.067em).
- **Layout:** full-width photographic bands alternating with tight product rows; 48–80px section gaps; 0px radius; flat near-black rectangular CTAs with white text — never a coloured pill.
- **Trust lesson:** Everlane's trust comes from *transparency as a design choice* — honest prices, honest copy, no decoration hiding anything. For Acharia the equivalent is: real Shopee price, real rating, real sales count, nothing invented. The design must leave nowhere for a fake claim to hide.
- **What to borrow:** warm off-white instead of stark white; uppercase micro-labels with tracking for eyebrows ("ACHADINHOS ATÉ R$50"); flat rectangular CTA.
- Sources: WebDesignHot — Everlane DESIGN.md (webdesignhot.com/design.md/everlane/); PANO — Everlane (pano.vasa.works/item/website-styles/everlane); Refero Styles — Everlane (styles.refero.design/style/34b4856c-cc2b-4164-ab90-1b87cf8e0213).

### 2.4 Glossier — feminine without pink chrome (2026 rebrand)

- **Palette (historic):** Glossier Pink `#FFEEF0` / `#F3ECEA` (Pantone 705 C), Soft White `#FFFFFF`, Charcoal `#222222`, Light Gray `#E5E5E5`. **Palette (2026 redesign):** pink retired to a footer wash `#FAF2F4` and a "Top-rated" badge `#F6E3E6` only; chrome is now white `#FFFFFF`, black `#000000`, light grey `#F7F7F7` / `#E8E8E8` (CTA), promo bar solid black.
- **Typography:** one family — Apercu Pro; display 32px regular, sentence case, −0.32px tracking; eyebrows 12px UPPERCASE, +0.04px tracking.
- **Layout:** minimalist product pages, clean gallery, prominent "Add to Bag", generous spacing; community / real-people photos throughout; conversational, first-person copy ("like a friend's recommendation, not a product listing").
- **Trust lesson (most important for Acharia):** femininity migrated *out of the chrome and into the photography and the voice*. The interface itself went neutral/black-white so the products and real people carry the warmth. And trust comes from UGC / real people, not from pink. **Do not make the store pink to signal "for women"** — that is the old look the user rejected.
- **What to borrow:** conversational microcopy; real-person framing; a pale blush used only as a wash/badge, never as a button or background.
- Sources: WebDesignHot — Glossier DESIGN.md (webdesignhot.com/design.md/glossier/); ColorPaletteGenerator — Glossier (colorpalettegenerator.ai/brands/glossier); Hostinger — 30 best ecommerce websites 2026, Glossier section; Elementor — 26 Ecommerce Website Examples, Glossier section.

### 2.5 Sephora — black/white authority + one strong accent, dense but organised

- **Palette:** Black `#000000` (primary), White `#FFFFFF`, Red accent `#E2231A` (CTA/highlights, sparingly), Light Gray background `#F6F6F6`, Border Gray `#E0E0E0`, text secondary `#666666`, muted `#999999`; success green `#008A05`.
- **Typography:** strong sans for UI; in redesign case studies, Didot-style serif for elegance + Segoe UI / clean sans for readability.
- **Layout:** dense catalogue done well — clear hierarchy, carousels by category/occasion, badges (NEW / LIMITED / ONLINE ONLY), ratings visible on cards, strong search + filters. The lesson is not density, it is *organisation*: a shopper can scan 100 products because every card has the same structure.
- **Trust lesson:** ratings, badges and consistent card structure let a shopper compare without thinking. Red is used only where action/attention is truly needed.
- **What to borrow:** identical card structure everywhere; rating + sales count on the card; red *not* used (navy+gold replaces it — red would read as "sale panic" here).
- Sources: ColorPaletteGenerator — Sephora (colorpalettegenerator.ai/brands/sephora); Sephora redesign case study (slideshare.net/slideshow/sephora-redesign-case-studypdf/251548360).

### 2.6 "Shop the look" editorial store — Revolve / Anthropologie

- **Pattern:** editorial story first, commerce second. A themed lookbook ("The vibe: the Western It girl heads to the mountains" — Revolve newsletter) with a styled full outfit, then each piece shoppable individually ("SHOP THE EDIT" / "SHOP THE LOOK"). Anthropologie does the same in physical space: distinct "shops within shops", natural light, texture, mannequins styled head-to-toe in *attainable* (not fantasy) outfits, so the shopper can imagine wearing it.
- **Trust/desire lesson:** people buy the *look*, not the item. A dress alone is a product; a dress + sandal + bag styled for "almoço de domingo" is a decision already made. This is the single highest-value section for Acharia: "Looks completos".
- **What to borrow:** one hero look per week, 3–4 shoppable pieces under it, each with its own price + CTA; occasion framing ("para o trabalho", "para a festa") instead of category framing alone.
- Sources: Revolve newsletter analysis (grabasaving.com/revolve.com/newsletter/new-this-week); Anthropologie store design (chrisniesen.substack.com/p/anthropologie-architecture-texture); Syte "Shop the Look" (lp.nayax.com/campaign/syte-shop-the-look/).

### Cross-store synthesis (the rules that repeat in all six)

1. **The interface is almost colourless; the photography carries the colour.** White/cream canvas, black/navy ink, one accent used sparingly.
2. **One or two typefaces maximum.** Hierarchy comes from size, weight and tracking — not from more fonts or more colours.
3. **0px (or near-0) radius, hairlines, no shadows, no gradients.** Sharp rectangles read as editorial/premium; rounded coloured pills read as appy/cheap.
4. **Generous whitespace is the luxury signal.** 48–80px+ between sections on desktop; never cram cards.
5. **Identical product cards.** Same image ratio, same text order, same price position — scannability = trust.
6. **Trust is shown, not claimed.** Real ratings, real sales counts, real store (Shopee) named plainly, clear price. No invented urgency.

---

## 3. Design system

### 3.1 Palette — deep navy chosen over deep green

**Decision: primary is Deep Navy `#0F2A43`. Deep green is rejected as primary (kept only as the success colour).**

Why navy, not green:

- **Trust:** navy is the most consistently "trustworthy" colour across cultures — banks, PayPal, Facebook/LinkedIn, IBM all use a deep blue to say "you can trust us with your money". For an affiliate store the click *is* a money decision (the shopper leaves to Shopee to pay), so the colour must lower anxiety, not just look pretty. Sources: Coloracci — Psychology of Blue in Design (coloracci.ai/blog/psychology-of-blue-in-design); Clairmonet — Blue Color Psychology (clairmonet.com/blue-color-psychology/): "Deep blues communicate professional expertise, financial stability, established authority, premium quality"; navy = "trust, stability, leadership".
- **Premium + feminine, without pink:** navy + cream + soft gold reads as "boutique / joalheria / editorial" — the same register as COS/Zara black-white, but warmer and less cold than pure black. Green would read as eco / natural / health — wrong story for fashion, and it would fight with product photography (many dresses are green/floral).
- **Contrast:** white text on `#0F2A43` passes WCAG AA easily (≈ 13:1); gold `#C9A86A` on navy is legible for labels/eyebrows; navy text on cream `#FAF7F2` is softer than black-on-white (less eye strain on mobile).
- **Differentiation from Shopee:** Shopee's brand is orange. Navy is its calm opposite — the store feels like a *curator* standing apart from the marketplace, which is exactly the value proposition ("eu já filtrei para você").

| Token | Hex | Usage |
|---|---|---|
| `--navy` (primary) | `#0F2A43` | Header, footer, primary CTA background, headings on cream, price, wordmark |
| `--navy-deep` | `#0A1E32` | Footer background, hero overlay (at low opacity), hover state of CTA |
| `--navy-mid` | `#1B3A5C` | Secondary button border, links on light backgrounds (hover) |
| `--cream` (page bg) | `#FAF7F2` | Main page background — warm, not stark white |
| `--white` (surface) | `#FFFFFF` | Product cards, modals, header surface |
| `--sand` (alt band) | `#F1EAE0` | Alternate section background ("Looks completos", "Por ocasião") — one band only, not every section |
| `--gold` (accent) | `#C9A86A` | Eyebrows, stars, thin rules, "escolhido a dedo" seal, price underline — **never a button fill, never a background** |
| `--gold-light` | `#E8DCC3` | Hairline dividers with warmth, badge backgrounds (with navy text) |
| `--blush` (wash only) | `#F6E8E6` | Pale wash for one badge / footer tint only — max 5% of any screen, following Glossier 2026 (pink retired to a wash) |
| `--ink` (text) | `#1A1A1A` | Body text, product names |
| `--muted` (secondary text) | `#5A6470` | Captions, metadata, "vendido na Shopee" — must still pass 4.5:1 on cream/white |
| `--border` | `#E5DED2` | Hairlines, card borders (1px) |
| `--success` | `#1E7A4C` | "Em estoque na Shopee" / confirmed info only — deep green lives here, not as brand primary |
| `--error` | `#B42318` | Errors / truly unavailable only. Never for urgency or countdowns |

**Usage rules (hard):**

- Max 3 colours on any screen: navy + cream/white + gold. Blush and sand are backgrounds, not additional colours.
- Gold is punctuation: eyebrows, stars, a 1px rule, a seal. If gold covers >5% of a screen, remove some.
- No gradients, no shadows (or one 0 1px 0 hairline only), no orange (Shopee's colour — the link *text* may say "Shopee", the chrome must not imitate it).
- Never use red for price, CTA or "promotion". Red = error only.
- Never invent a discount colour: there is no "old price struck through" unless Shopee itself shows that price at click time — see §3.4.

### 3.2 Typography

**Pairing: Fraunces (display serif) + Inter (clean sans).**

- **Why Fraunces over Playfair Display:** Playfair is the most-used fashion serif on the web — elegant but generic, and its thin strokes get fragile at small sizes. Fraunces is a variable serif with soft, slightly wonky old-style curves: warmer, more distinctive, still editorial, and it holds up better on mobile. It reads as "boutique with personality", Playfair reads as "template". Fraunces is the display voice; Inter does all the work.
- **Why Inter for body:** built for screens, excellent at 14–16px, neutral enough to disappear — the product and the price should be noticed, not the body font. This is the same serif-display + sans-body pattern the references endorse: "Playfair Display + Inter: Luxury goods, fashion, jewelry" and "Fraunces + Inter" are both listed as proven elegant pairings (Tenten — Typography for Ecommerce; The Hang Line — Best Google Fonts Combinations 2026).

**Google Fonts:**

- Fraunces: https://fonts.google.com/specimen/Fraunces
- Inter: https://fonts.google.com/specimen/Inter
- Import (load only the weights used):
  `https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600;700&display=swap`
- Fallbacks: Fraunces → Georgia, 'Times New Roman', serif. Inter → -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif.
- Load with `display=swap`, preload the two files; never load more than 2 families / 6 weights total.

**Type scale (mobile-first):**

| Element | Mobile | Desktop | Weight / line-height / tracking |
|---|---|---|---|
| H1 hero (Fraunces) | 34px | 56px | 600, 1.05, −0.01em |
| H2 section (Fraunces) | 26px | 36px | 600, 1.10, −0.01em |
| H3 card / look title (Fraunces) | 20px | 22px | 500, 1.20 |
| Eyebrow / label (Inter) | 11px | 12px | 600, 1.40, +0.12em, UPPERCASE, gold or navy |
| Body (Inter) | 15px | 16px | 400, 1.60 |
| Body small / caption (Inter) | 13px | 14px | 400, 1.50, muted `#5A6470` |
| Price (Inter) | 20px | 22px | 700, 1.20, navy |
| Price small on card (Inter) | 16px | 17px | 700, 1.20, navy |
| Button (Inter) | 15px | 16px | 600, 1.40, +0.02em |
| Nav link (Inter) | 14px | 14px | 500, 1.50, +0.02em |

**Rules:** headings sentence case (never ALL-CAPS except eyebrows); never set body text in Fraunces; never use weight 700 in Fraunces; never go below 13px for any text a shopper must read (price, CTA, rating); line-height never below 1.4 for body.

### 3.3 Layout — mobile-first

- **Breakpoints:** mobile 360–767px (base), tablet 768–1023px, desktop ≥1024px (max content width 1200px, centred, 24px side padding mobile / 48px desktop).
- **Grid:** mobile 2 columns for product cards (thumb-friendly, like Shopee/Pinterest), 1 column for hero and looks; tablet 3 columns; desktop 4 columns. Gap: 12px mobile / 20px desktop. Section gap: 48px mobile / 80px desktop (Everlane/COS rule).
- **Product cards:** image aspect ratio **3:4** (portrait, fashion standard) — never square, never 1:1 for clothing; image fills the card top, no padding inside the image; text below on white: product name (2 lines max, ellipsis), rating ★ + number + sales count (real Shopee data only), price large in navy, CTA link/button below. Card: white `#FFFFFF`, 1px border `#E5DED2`, **0px radius**, no shadow. Hover (desktop only): image scales 1.02, no colour change.
- **Header (sticky):** white, 56px mobile / 72px desktop, 1px bottom hairline. Left: hamburger (mobile) / wordmark **Acharia** centred on mobile, left on desktop. Right: search icon + "Achadinhos" link only. No cart (there is no checkout — purchase happens on Shopee; a fake cart would be dishonest). Announcement bar above header, navy background, white 12px text, one line only, real info only (e.g. "Compra finalizada na Shopee — pagamento seguro por lá").
- **Mobile navigation:** bottom nav (thumb zone) with 4 items only — Início, Achadinhos, Looks, Por ocasião — plus hamburger for the rest. Bottom nav is preferred over hamburger-only: the shopper's thumb is already there, and the 4 destinations are the whole store. Sticky bottom CTA on product detail: full-width navy button, 56px tall, always visible while scrolling the product.
- **Whitespace:** every section starts with eyebrow (gold, uppercase) → H2 (Fraunces) → one line of subcopy (Inter, muted) → content. No section without that header. No two sections with the same background back-to-back.
- **Images:** real product photos only (Shopee originals, lightly improved per the existing image rule — product identical). No stock-photo models pretending to be the product. Hero image: one real look, full-bleed on mobile (aspect 4:5), editorial crop, no text baked into the image.
- **Accessibility:** tap targets ≥48px; contrast ≥4.5:1 for all text; focus ring 2px navy outline; `alt` text = product name + colour, never keyword-stuffed.

### 3.4 Buy button (CTA) + price — the trust-critical component

**Primary CTA (product card + product page):**

- Shape: rectangle, **0px radius** (or 2px max), full-width on mobile, min-height 52px, navy `#0F2A43` fill, white Inter 600 15–16px text.
- Hover / pressed: `#0A1E32`. No gradient, no shadow, no animation beyond a 150ms colour fade.
- **Copy options (use one per context, never all at once):**
  1. `Quero esse achadinho` — product card / hero (warm, first person, matches the brand voice)
  2. `Ver na Shopee` — product page, secondary line under the primary button OR the primary button when the shopper needs clarity about where the purchase happens
  3. `Ver o look completo` — "Looks completos" section (opens the look, each piece keeps its own CTA)
- **Do not use:** "COMPRE AGORA!!!", "ÚLTIMAS UNIDADES", "CORRE QUE ACABA", "50% OFF" (unless Shopee shows it), "Garanta já o seu" with a countdown.

**Trust microcopy — directly under the CTA, 13px muted, with a small lock/star icon:**

- `Compra segura na Shopee · pagamento por lá` (always — this is the single most important line: it tells the shopper *where* the money goes)
- `Avaliação real de quem comprou: ★ 4,9 · 10 mil+ vendas` — **only with the real Shopee numbers for that product at publish time; if the numbers change, update or remove the line**
- `Preço e frete conferidos na Shopee — podem variar por lá` (honest disclaimer, small, always present on product pages)

**Price display (never invent a discount):**

- Big price: `R$ 49,90` — Inter 700, 20–22px, navy `#0F2A43`. Format always `R$ XX,XX` (comma decimal, pt-BR).
- Under it, 13px muted: `à vista na Shopee` — only if that is literally how Shopee presents it; otherwise `Preço na Shopee`.
- **No struck-through "old price"** unless the Shopee listing itself shows a de→por at the moment of publishing, and then show exactly Shopee's numbers with the source noted ("preço Shopee em 06/12/2026"). No invented "de R$ 99 por R$ 49".
- **No fake instalments.** Do not write "12x de R$ 4,16" unless Shopee shows that instalment for that product. If unknown, omit instalments entirely.
- **Subtle urgency ONLY with real data:** allowed — `10 mil+ vendas` / `★ 4,9 (2.314 avaliações)` / `Mais vendido nesta categoria na Shopee` (only if true). Forbidden — "restam 3 unidades", "oferta termina em 02:14:33", "última chance", any countdown, any stock number not from Shopee.

### 3.5 Sections — desire, in order (homepage)

1. **Hero** — see §4. One look, one phrase, one CTA. No carousel, no slider, no pop-up.
2. **Trust strip (under hero, 4 items, icons + 13px text, no claims beyond these):**
   `Compra segura na Shopee` · `Avaliação real de quem comprou` · `Preço conferido na Shopee` · `Escolhido a dedo, não é catálogo`
3. **Escolhidos a dedo** — "A curadoria da semana": 8 products, 2-col mobile grid, each card with real rating + sales. Intro line explains the filter in one sentence ("Só entra aqui o que tem avaliação boa, muitas vendas e preço justo").
4. **Achadinhos até R$50** — price-led section, the traffic driver. Same card, with a gold eyebrow `ATÉ R$50`. No "50% OFF" language.
5. **Looks completos** — "Shop the look": 1 hero look (photo 4:5) + 3–4 pieces below it, each with price + `Quero esse achadinho`. New look every week. This is the desire engine — sell the outfit, not the item.
6. **Por ocasião** — 5 visual tiles (image + label, 3:4 or 1:1 tiles): Dia a dia · Trabalho · Festa · Praia · Treino. Each tile links to a filtered list. This replaces a generic category menu — the shopper thinks in occasions, not in taxonomies.
7. **Como funciona** — 3 steps, plain language, no hype: `1. Você escolhe o achadinho aqui` → `2. Clica e vai para a Shopee` → `3. Compra por lá, com segurança`. This section exists to remove the one fear ("é golpe?") before it forms.
8. **Footer** — navy `#0A1E32`, white text: wordmark, one line about the store ("Curadoria de achadinhos femininos na Shopee"), links (Início / Achadinhos / Looks / Por ocasião), and the honest disclosure: "Acharia é uma vitrine de afiliada: ao comprar na Shopee pelos nossos links, podemos receber uma comissão, sem custo extra para você. Preços e disponibilidade são da Shopee e podem mudar." No fake address, no fake CNPJ, no fake "atendimento 24h".

### 3.6 What this design will NOT do (hard rules)

- No invented testimonials, no fake reviews, no stock photos presented as customers.
- No fake "last units", countdowns, fake discounts, fake "old price".
- No pink chrome, no purple gradients, no rounded coloured pills, no emoji in headings/buttons.
- No pop-up on entry, no "gire a roleta", no newsletter wall before browsing.
- No cart / checkout on this site — the purchase is on Shopee, and the design must say so plainly.
- No more than 2 fonts, 3 colours per screen, 1 accent use per component.

---

## 4. Copy — hero + section headlines (PT-BR, feminine, warm, non-pushy)

### Hero

- **Eyebrow:** `ACHADINHOS ESCOLHIDOS A DEDO`
- **Headline (Fraunces):** `Bonito, bom e com preço justo. A gente já garimpou para você.`
- **Subheadline (Inter):** `Vestidos, blusas, calçados e acessórios femininos na Shopee — só entra aqui o que tem avaliação real, muitas vendas e aquele preço que cabe no dia a dia.`
- **CTA (primary):** `Quero esse achadinho`
- **Microcopy under CTA:** `Compra segura na Shopee · Avaliação real de quem comprou`
- **Alt hero headline (if the first feels long on mobile):** `Achadinhos lindos, sem pagar caro.`

### Section headlines

1. **Escolhidos a dedo:** `Escolhidos a dedo, não é catálogo`
   Sub: `Toda semana, a gente separa poucos — só os que valem o clique.`
2. **Achadinhos até R$50:** `Achadinhos até R$50 que parecem muito mais caros`
   Sub: `Preço pequeno, look grande. Tudo conferido na Shopee.`
3. **Looks completos:** `O look inteiro, pronto para você`
   Sub: `Vestido, sandália e bolsa combinando — é só escolher as peças que você quer.`

### "Por ocasião" tile labels

Dia a dia · Trabalho · Festa · Praia · Treino — each with one warm line, e.g. Trabalho: `Elegante sem esforço, para o dia inteiro.`

---

## 5. The 3 most important design decisions

1. **Navy `#0F2A43` + cream `#FAF7F2` + soft gold `#C9A86A`, and nothing else.** Trust is a colour decision before it is a copy decision. Navy does the job banks and PayPal use it for; cream warms it so it reads as feminine-boutique, not corporate; gold is punctuation only. Pink was deliberately retired to a wash (Glossier 2026 lesson) — femininity lives in the photography and the voice, not in the chrome.
2. **One serif for desire (Fraunces) + one sans for clarity (Inter), with identical 3:4 product cards everywhere.** The serif makes the shopper *feel* something; the identical cards make her *trust* what she sees. Scannability is the conversion feature — Zara/COS/Everlane all prove that restraint, not decoration, sells.
3. **Honesty as a component, not a slogan.** The CTA says where the money goes ("Compra segura na Shopee"), the price shows only what Shopee shows, and urgency is allowed only as a real number (sales count / rating). A store that never has to be believed — because everything checkable is checkable — is the only kind of affiliate storefront that earns a second visit.

---

## 6. Sources

- Zara: Refero Styles (styles.refero.design/style/97823ba1-ee1e-489d-aefd-8d72a578669a); PANO (pano.vasa.works/item/website-styles/zara); ColorPaletteGenerator (colorpalettegenerator.ai/brands/zara)
- COS: Refero Styles (styles.refero.design/style/7922b756-2d0f-4a58-8fa6-39d40264fe66); PANO (pano.vasa.works/item/website-styles/cos)
- Everlane: WebDesignHot (webdesignhot.com/design.md/everlane/); PANO (pano.vasa.works/item/website-styles/everlane); Refero Styles (styles.refero.design/style/34b4856c-cc2b-4164-ab90-1b87cf8e0213)
- Glossier: WebDesignHot (webdesignhot.com/design.md/glossier/); ColorPaletteGenerator (colorpalettegenerator.ai/brands/glossier); Hostinger — 30 best ecommerce websites 2026
- Sephora: ColorPaletteGenerator (colorpalettegenerator.ai/brands/sephora); Sephora redesign case study (slideshare.net/slideshow/sephora-redesign-case-studypdf/251548360)
- Revolve / Anthropologie "shop the look": Revolve newsletter analysis (grabasaving.com/revolve.com/newsletter/new-this-week); Anthropologie store design (chrisniesen.substack.com/p/anthropologie-architecture-texture); Syte Shop the Look (lp.nayax.com/campaign/syte-shop-the-look/)
- Colour psychology (navy/trust): Coloracci (coloracci.ai/blog/psychology-of-blue-in-design); Clairmonet (clairmonet.com/blue-color-psychology/)
- Font pairing: Tenten — Typography for Ecommerce (tenten.co/shopify/typography-ecommerce-font-pairing-shopify/); The Hang Line — Best Google Fonts Combinations 2026 (thehangline.com/best-google-fonts-combinations-for-modern-websites-2026/)
- Name checks (2026-12-06, web search): "Amora" — Amora Store Brás, Amora Fashion Goiânia; "Lunara" — Lunara Moda Feminina Uberlândia (@lunaramodafeminina_); "Beluna" — Beluna & Beluna LTDA São Paulo (active CNPJ); "Lumara" — thelumara.com; "Luarina" — Luarina Lumiar/RJ; "Achadinhos da Bella" — achadinhosdabella.com.br; "Acharia" — no direct identical store found in that search (only unrelated generic achadinhos pages). **This is a web screen only — check @acharia / acharia.com.br / INPI before launch.**
