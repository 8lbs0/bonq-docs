# Ground Support Equipment - Pre-order Research (as of 2026-10-12)

Scope: LiPo/Li-ion charger + DC PSU, LiPo safety bags, smoke stopper, 7" test-mule frame, small essentials.
Verification status: search-result snippets only. Two manufacturer/retailer pages returned 403/404 on fetch, so frame specs are from search snippets and marked UNVERIFIED where noted. Prices are retailer listings seen on search; stock changes often.

## 1. Charger (6S LiPo / LiHV / Li-ion, 1000 W on DC input)

| Option | Key specs | DC PSU needed? | Price | Vendor | Recommendation |
|---|---|---|---|---|---|
| HOTA F6+ 1000W quad-channel | 1-6S; LiHV/LiPo/Li-ion per listing; 1000 W on DC (AC capped 500 W); DC input 6.5-30 V, XT90; 60 A max; 1000 mA balance per channel | Yes, DC supply (AC version limits output) | UNVERIFIED on this run (listing page fetch failed; check current price) | https://www.racedayquads.com/products/hota-f6-4-500w-15a-1-6s-dual-channel-ac-dc-smart-charger-grey | Best fit for 1000 W + Li-ion. Verify price and stock first. |
| ToolkitRC Q6AC | 4 ch, 15 A x4; AC 400 W / DC 1200 W max (250 W at 15 A x4 on DC per listing); 800 mA balance; wireless quick charge | DC input 7-30 V; AC version has built-in supply | Listing seen, price not captured | https://pyrodrone.com/collections/chargers-1/products/toolkitrc-q6ac-ac-400w-dc-1000w-wireless-quick-charge-15ax4-channels-battery-charger | Good if you want 4 packs at once. Pyrodrone listing showed out of stock. |
| Junsi iCharger S6 | 1 ch, 6S, 40 A, 1100 W; DC 9-32 V, XT90; LiHV; >2 A balance | Yes, DC supply | Sold out on Supergdrift (pre-order) | https://supergdrift.com/products/icharger-s6-lilo-lipo-life-nimh-nicd-dc-battery-charger-6s-40a-1100w-junsi-jun-s6 | Strong single-channel option if you can wait for stock. |

Fallback (not 1000 W): ISDT Q6 Nano 200 W / 8 A, 1-6S, DC 10-30 V, approx. GBP 30 to USD 65 by retailer, widely listed as discontinued at some sellers (https://www.buddyrc.com/products/isdt-q6-nano-battgo-200w-8a-colorful-pocket-battery-balance-charger-for-1-6s-lipo-battery). Fine for a few packs, too slow for daily use at 1000 W.

### DC power supply (for a 1000 W charger)
| Option | Specs | Price (retail snippets) | Note |
|---|---|---|---|
| Mean Well LRS-350-24 | 24 V, 14.6 A, 350 W, AC in | about USD 19-44 (LCSC ~ $18.68 ref; Jameco $32.10; Future $32.97) | Only 350 W; too small for full 1000 W charge. Okay for 2 A to 4 A charge. https://www.lcsc.com/product-image/C95189.html |
| Mean Well HRPG-1000-24 | 24 V, 42 A, 1008 W, AC in 90-264 V; PFC | Jameco $218.50 | Matches the 1000 W charger output. https://www.jameco.com/z/HRPG-1000-24-MEAN-WELL-1000W-AC-DC-Enclosed-Switching-Power-Supply-24V-42A_2282831.html |
| Mean Well SE-1000-24 | 24 V, 1000 W, third-party seller | about USD 169 (Walmart) | Cheaper, unverified seller. https://www.walmart.com/ip/Mean-Well-SE-1000-24-Power-Supply-1000W-24V/5783159200 |

Pairing note: the HOTA and Junsi list 6.5-32 V DC input, so a 24 V supply is compatible. Confirm the charger's max DC input before buying.

## 2. LiPo safety bags

| Option | Specs | Price | Vendor | Recommendation |
|---|---|---|---|---|
| BetaFPV LiPo Drone Safety Handbag | 165 x 90 x 120 mm; "fireproof / waterproof" (manufacturer claim, no independent test found) | $6.99 | https://betafpv.com/products/lipo-battery-drone-safety-handbag | Too small for most 6S 3000+ mAh packs. Check fit. Expedited shipping suspended per seller. |
| Pyrodrone LiPo Bag, lunch-box style | 8 x 6 x 6 in; listed capacity up to 12x 1250 mAh 6S packs; ground shipping only (US) | $11.99 | https://pyrodrone.com/collections/new-products/products/pyrodrone-lipo-bag-lunch-box-style | Best size fit for 6S 3000-3500 mAh. Pick this one. |

Note: neither bag is a certified fire vault. Charge only under supervision.

## 3. Smoke stopper (XT60, 6S)

| Option | Specs | Price | Vendor | Recommendation |
|---|---|---|---|---|
| iFlight Smart Smoke Stopper (XT30/XT60) | 2-6S; 0.7 A hold / 1.2 A trip (per listing) | $10.99 (some pages sold out) | https://pyrodrone.com/collections/new-products/products/iflight-smart-smoke-stopper-xt60-xt30 | Best value for 6S. Still verify with a multimeter. |
| ViFly Short Saver 2 (XT30/XT60) | Second-gen short-protection unit | $15.99 | https://pyrodrone.com/collections/fc-accessories/brand_vifly | Pick if the iFlight is out of stock. |
| TBS or JHEMCU smoke stopper (1-6S) | Resettable fuse design | $7.99 (TBS); $6.99 (JHEMCU) | https://pyrodrone.com/collections/smoke-stoppers | Budget option. Confirm current amp rating for 6S. |

## 4. 7" test-mule frame (30x30 stack)

| Option | Arm | Wheelbase | Stack | Price | Notes |
|---|---|---|---|---|---|
| Diatone Roma F7 | 6 mm | 290 mm | 30.5 x 30.5 (M3) + 20 x 20 | Discontinued at GetFPV; listed at MyFPVStore (https://www.myfpvstore.com/olbf) | Good geometry, but may be hard to buy. |
| KHARAK 320 mm (FT Systems) | 6 mm, reinforced carbon | 320 mm | 30.5 x 30.5 + 20 x 20, M3 hardware | Not captured | Stiffest of the set, good for a test mule. https://ft.systems/en/wp-json/wp/v2/product/3352 |
| HGLRC MY7 LR | 6 mm | 335 mm | 30.5 x 30.5 FC, 20 x 20 VTX | Not captured | Longer wheelbase gives more prop room. https://www.getfpv.com/multi-rotor-frames/6-quad-frames/hglrc-my7-7-lr-frame-kit.html |
| GEPRC MOZ7 | 6.0 mm | not captured | up to 30.5 x 30.5 | Not captured | Alternative. https://www.fpv24.com/en/geprc/geprc-moz7-fpv-frame-7-inch-black |

Checks against your requirements:
- 7" prop clearance: all of these are 290 mm+ wheelbase, which fits 7" props. UNVERIFIED for specific frame; confirm max prop size on each product page.
- Arm thickness: 6 mm on Roma F7, KHARAK, MY7, MOZ7. Probots Mark4 is 5 mm, so it fails your 6 mm check.
- Stack mount 30x30: all listed options use 30.5 x 30.5 M3 (Pi 5 board is 85 x 56 mm, so it cannot sit on a 30.5 mm stack directly).
- Raspberry Pi 5 (85 x 56 mm) room: none of these list a Pi mount. You will need a top plate or standoff bracket above the stack, or a 3D-printed mount on the arms. Plan for a top plate, UNVERIFIED for each frame.

## 5. Small essentials teams forget
- XT60 pigtails and spare XT60 connectors (1-2 per pack, plus one spare set for the charger lead).
- Silicone wire, 18 to 22 AWG, for battery and Pi power runs.
- Prop wrench and spare props (7" props, plus spare set).
- Battery strap (hook-and-loop) to hold packs in the frame.
- LiPo voltage checker (per-cell beeper) and a multimeter.
- Soldering iron rated for XT60 and 12 AWG (60 W+ with a large tip; a 100 W+ station is safer).

## Total cost estimate (ground equipment only, rough)
- Charger (HOTA F6+ or Junsi S6): about $200-300 (verify, one listing sold out).
- DC PSU (HRPG-1000-24): about $218.
- Safety bag (Pyrodrone): $11.99.
- Smoke stopper (iFlight): $10.99.
- Test frame (KHARAK or MY7): UNVERIFIED, price not captured.
- Essentials: not priced.

Estimated total for charger + PSU + bag + smoke stopper: about $440-540 before the frame and essentials.

## Open questions
1. Do you want 1000 W charging, or a 350 W unit (LRS-350-24 + smaller charger) to save money?
2. Confirm Li-ion charge profile (cell voltage limits) on the chosen charger before using Li-ion packs.
3. Frame price and prop clearance still need checking on the manufacturer pages (fetch was blocked).
