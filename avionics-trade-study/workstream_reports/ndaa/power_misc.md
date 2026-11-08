# NDAA origin review: power system, servo, small parts, ground support (as of 2026-10-16)

Legal framing: FY2020 NDAA Sec. 848 / FY2023 Sec. 817 / ASDA cover flight controllers, radios, data links, cameras, gimbals, GCS, software. Batteries, BECs, servos, connectors, wire, capacitors and chargers are not named categories, so origin is informational. (FY2024 NDAA Sec. 154 is a DoD battery-procurement ban on CATL/BYD/Envision/EVE/Gotion/Hithium cells; none of the packs below use those cells. Not a drone-component rule; not independently re-verified here.)

## 1. Flight battery (6S1P 21700, ~4.5 Ah, >=45 A, XT60, ~430 g)
| Item | Origin | NDAA-leaning option | Evidence | Price | Stock |
|---|---|---|---|---|---|
| Current: Auline / Flywoo 6S P45B | Pack China; cells Molicel (Taiwan) | - | brand HQs, UNVERIFIED pack country | ~$100-125 | - |
| **Upgrade Energy Dark Lithium RED 6S 4500 mAh (P45B, 45 A, XT60, 428 g)** | Pack: "designed and made in the USA" (LA/Torrance CA per directories); cells Molicel (Taiwan) | **Primary pick; exact spec match** | [Progressive RC listing](https://www.progressiverc.com/products/upgrade-energy-dark-lithium-red-6s-4500mah-li-ion-battery) (vendor self-declared) | $124.99 | **SOLD OUT** at Progressive RC; check Upgrade Energy direct/GetFPV |
| Upgrade Energy Dark Lithium RED 6S 2800 / 5600 mAh | USA | Fallback (5600 mAh is heavier, ~2x cells?) | [GetFPV](https://www.getfpv.com/upgrade-energy-dark-lithium-red-5600mah-6s-22-2v-30c-li-ion-battery-xt60.html): US-made, but GetFPV flags NDAA "No" (conflicts with a directory saying "fully NDAA compliant"; cell origin Taiwan likely the reason) | UNVERIFIED | UNVERIFIED |
| Upgrade Energy Dark Lithium V2 6S 4200 mAh (older cell) | USA | Fallback | [GetFPV](https://www.getfpv.com/upgrade-energy-dark-lithium-v2-21700-4200mah-6s-22-2v-25c-li-ion-battery-xt60.html) | UNVERIFIED | Out of stock |
| Lumenier NAV 5000 mAh 6S 21700 XT60 "NDAA" | UNVERIFIED (pack country and cell not confirmed; GetFPV page returned 403) | Fallback; 5 Ah is slightly heavier, check weight and C-rating | [GetFPV](https://www.getfpv.com/lumenier-nav-5000mah-6s-21700-lithium-ion-battery-xt60-ndaa.html) (retailer "NDAA" label only) | UNVERIFIED | Listed as in stock per search snippet |

Notes: Upgrade Energy says it uses Molicel and Amprius cells (Amprius = US, silicon-anode, much costlier, not needed). Samsung/LG packs (Korea) are an option for allied-cell strictness but I found no 6S 4.5 Ah example. Recommend Upgrade Energy, call/email for current stock and a written NDAA/cell-origin statement (not contacted). Cost delta vs budget: about +$0-25.

## 6S 3000-3300 mAh dev packs
No US/EU/Korean 6S 3000-3300 mAh LiPo found. Closest: Upgrade Energy 6S 2800 mAh Li-ion (US made; [GetFPV](https://www.getfpv.com/upgrade-energy-dark-lithium-red-2800mah-6s-22-2v-30c-li-ion-battery-xt60.html), price UNVERIFIED, stock UNVERIFIED). iFlight FULLSEND 6S 3300 (Chinese brand, sold out). Recommendation: dev packs are test-only ground-use items and not covered; keep CNHL or similar, or reuse the Upgrade Energy 2800 Li-ion packs if a flight-test aircraft must be entirely compliant.

## 2. BECs
| Item | Origin | Replacement | Evidence | Price |
|---|---|---|---|---|
| Matek BEC12S-PRO | Mateksys: HQ UNVERIFIED (commonly said Taiwan/China; one retailer lists "Origin: Mainland China"; I could not confirm a registered address). Treat as China-possible. | **Pololu D36V50F5 (5 V, 5.5 A typ. max, 6-50 V in)** | [Pololu product 4091](https://www.pololu.com/product/4091): "We manufacture these boards in-house at our Las Vegas facility" (vendor statement; components imported, not a formal origin declaration) | $39.95 (1), $36.75 (5+), backorder allowed/rationed |
| Matek Micro BEC | same | Pololu D24V10F5 or D36V28F5-class (5 V servo rail; UNVERIFIED pricing/stock, not fetched) or run servo from the Pololu 5 V rail | Pololu pages | ~$10-20 |

Gotcha: the D36V50F5 rated max input is 50 V (6S max 25.2 V is fine). Continuous current of 3.5-8 A is heat limited; Pi 5 needs ~5 A peak at 5 V, so add airflow or a heatsink and leave margin. Pi 5 wants 5.1 V; Pololu 5 V is +/-4%, so verify the Pi does not throttle (set max current/USB PD workaround). Pololu also has a 5.1 V... UNVERIFIED variant list. Cost delta about +$17 (replacing Matek $22.99).

## 3. Release servo (12-20 g, >=1.5 kg-cm, 5-6 V)
| Option | Origin | Spec | Evidence | Price | Rec |
|---|---|---|---|---|---|
| EMAX ES08MA II | China | - | current | $13.49 | replace |
| **Hitec HS-65MG / 65MG+** | Hitec RCD (Korea HQ; US office Poway CA); made in Philippines | 11.9-12.5 g, 2.2 kg-cm @6 V, 1.8 @4.8 V, metal gear, analog | [Hobbyetc](https://store.hobbyetc.com/parts/view/48182) lists Philippines; [GetFPV 65MG+](https://www.getfpv.com/hitec-hs-65mg-metal-gear-analog-micro-servo.html) "Country of manufacture Philippines"; [MotionRC specs](https://www.motionrc.com/collections/hitec-servos/products/hitec-hs-65mg-metal-gear-sub-micro-servo-hrc32065s) | ~$33 (Hobbyetc sale; retail ~$40-50) | **Primary** |
| Hitec HS-5055MG | China (listing) | - | [Hobbyetc](https://store.hobbyetc.com/parts/view/35877) | $23.99 | No |
| MKS DS450 | Taiwan | metal gear micro digital; torque UNVERIFIED | [eBay listing](https://www.ebay.de/itm/121951007209) | ~$35 | Fallback |
| Savox SH-0264MG | Taiwan (UNVERIFIED for this model) | 15 g, 1.2 kg-cm @6 V (below 1.5 spec) | [Lindinger](https://lindinger.at/en/RC-ELECTRONICS/Servos-Accessories/Servos-Digital-Low-Voltage/SAVOEX-SH-0264MG-6V-1-2KG-0-06-DIGITAL-SERVO/9796801) | UNVERIFIED | No (too weak) |
| Savox SH-0253 Plus | Taiwan UNVERIFIED | 13.6 g, 2.2 kg-cm @6 V | Lindinger | UNVERIFIED | Fallback |
| Futaba, Spektrum | Not researched; Spektrum servos generally are made in China. KST excluded. | | | | UNVERIFIED |

Latch load is tiny (227 g block, mechanical latch), so 2.2 kg-cm is plenty. Cost delta about +$20.

## 4. Connectors, wire, capacitors
- Amass XT60 (China): not a covered component. Non-China equivalents: Anderson Powerpole (US, Anderson Power Products, Massachusetts; lower-current ratings, 15-45 A) and TE/Molex/Deutsch parts (Sure-Seal/Mini-Fit class) are bulkier and not drop-in with XT60 packs. Upgrade Energy packs ship with XT60, so keeping XT60 is pragmatic. Genuine-Amass origin UNVERIFIED anyway. Recommend: keep, and document as not covered. Not individually researched; UNVERIFIED availability/prices of alternatives.
- Silicone wire: not researched in detail. Options are US distributors (e.g. Powerwerx / Remington Industries) but their wire is typically imported (origin UNVERIFIED). Not covered; keep.
- Capacitor Panasonic EEU-FR1H102 (1000 uF 50 V): Panasonic is Japanese; country of manufacture of FR series is commonly Japan/Malaysia/China plants (UNVERIFIED). Not covered. Alternatives: Nichicon/Rubycon (Japan HQ), or Kemet/Vishay; DigiKey/Mouser report country of origin per part, so check at order.

## 5. Charger and bench tools (ground support, not covered)
| Item | Origin | Alt | Evidence | Price |
|---|---|---|---|---|
| ToolkitRC M7AC / ISDT / iCharger | China | - | - | - |
| Revolectrix CellPro PowerLab 8 v2 (1344 W, 40 A, 6S+) | Revolectrix (US, Michigan; manufacturing location UNVERIFIED) | Primary non-China option; Li-ion mode UNVERIFIED (supports Li-ion chemistries per product line, confirm) | [Retail listings](https://www.racer.lt/coupon/revolectrix-cellpro-powerlab-8-v2-1344w-40a-dc-battery-charger-4551.html); [FMA Dual PowerLab 8 Touch II](https://www.progressiverc.com/en-de/products/fma-dual-powerlab-8-touch-series-ii) | ~$240-480 (old data: $240 original, $479.99 Touch II, sold out); needs a DC supply |
| Hobby alternatives (Graupner, Hyperion) | Not researched | | | UNVERIFIED |
| Watt meter | Not researched for non-China options. Alternatives are Wattmeter-type from Turnigy/Hobbyking (China). Treat as not covered, keep WM150, or use a bench power meter from a US lab brand (e.g., Fluke, UNVERIFIED model). | | | |

Recommendation: ground tools are not "covered", so keeping the ToolkitRC charger is defensible. PowerLab is a ~$250-450 premium.

## Sources
Progressive RC UE listing, GetFPV (UE 2800/5600/4200, Lumenier), UST article [advanced-ndaa-compliant-battery-packs](https://www.unmannedsystemstechnology.com/2026/06/advanced-ndaa-compliant-battery-packs-for-mission-critical-uavs/) (403 when fetched; snippet only), Pololu 4091, Hobbyetc, MotionRC.

## Open questions
Upgrade Energy P45B stock and written NDAA/cell statement; Mateksys corporate origin; Lumenier NAV cell/pack origin; Pololu 5.1 V option; PowerLab Li-ion mode and manufacturing site.
