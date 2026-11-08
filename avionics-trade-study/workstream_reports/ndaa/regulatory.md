# What "NDAA compliant" legally requires for the BONQ quadcopter (as of 2026-10-16)

Scope: the regulatory baseline the team should use to triage the BOM. Primary sources are cited inline, with a source list at the end. Items not confirmed against primary text are marked **UNVERIFIED** or "secondary".

---

## 0. Bottom line (read this first)

1. **Only one law has a component list: FY2020 NDAA Sec. 848, as amended by FY2023 NDAA Sec. 817.** It names **flight controllers, radios, data transmission devices, cameras, gimbals**, any **ground control system or operating software**, and any **network connectivity or data storage**. A part fails if it was *manufactured in* China (including Hong Kong), Russia, Iran or North Korea, **or** was made *by an entity domiciled in* one of them. Ground software and the GCS fail if they were *developed* there. **Motors, ESCs, batteries, GNSS, rangefinders, props, servos and BECs are not named.** Sec. 848 binds only DoD (the "Department of War" in 2025-26 documents) and DoD contractors.
2. **The American Security Drone Act (ASDA, FY2024 NDAA Secs. 1821-1833) has no component list.** It looks only at who *manufactured or assembled* the drone: an entity on the FASC list in SAM.gov, which today is just the Consolidated Screening List. It binds federal agencies and, since **22 Dec 2025**, anyone spending federal contract or grant money. A student-assembled drone is not "manufactured or assembled by a covered foreign entity", so ASDA is essentially irrelevant to this airframe.
3. **The 2025-26 regime is broader, but it is not "NDAA".** Since **22 Dec 2025** the **FCC Covered List** includes *all foreign-produced* UAS and "UAS critical components". That covers every foreign country, Taiwan included, and the components include **motors, batteries/BMS, navigation, sensors/cameras, radios and FCs**. The effect is limited, though: it only blocks **new FCC equipment authorizations**. It does not stop the purchase, import or use of models that were already authorized. Blue UAS-listed and Buy-American "domestic end product" items are exempt until **1 Jan 2028**.
4. **Coming next, not yet law:** the Senate FY2027 NDAA (S. 4784, Sec. 847) would add **communications devices, navigation systems, sensors, batteries, motors and ESCs** to Sec. 848. One year after enactment it would also reach **subcomponents and raw materials** from China. The House passed H.R. 8800 on 22 Jul 2026, and as of the latest CRS note no FY2027 NDAA had been enacted. If this passes in roughly December 2026, today's "arguably not covered" parts become covered for DoD.
5. **The team and Dassault Systemes are almost certainly not legally bound.** Sec. 848 binds DoD, ASDA binds federal agencies and federal-fund recipients, and the FCC rule binds equipment authorizations. A private-sponsored capstone is outside all of them, unless (a) the drone or design is delivered to DoD or a federal agency, (b) federal grant money buys or operates it, or (c) a state law covers public universities (Florida, Arkansas, Connecticut and others; check yours). The sponsor most likely wants the BOM to **mirror what a defense customer would demand**. **UNKNOWN:** whether Dassault's sponsorship agreement states a definition. Ask them in writing.
6. **Recommended standard:** comply **strictly** with Sec. 848 for the named categories (Tier A below). Apply the FY2027 Senate list (motors, ESCs, batteries, GNSS, sensors) **best-effort** (Tier B). **Record origin only** for everything else (Tier C). Keep a dated compliance matrix with evidence links.

---

## 1. The law, item by item

### 1.1 FY2020 NDAA Sec. 848 (Pub. L. 116-92), as amended by FY2023 NDAA Sec. 817 (Pub. L. 117-263)
Codified as a note to 10 U.S.C. 4871 (originally 10 U.S.C. 2302 note). Current text from the govinfo 2023 U.S. Code and Cornell LII. LII credits only Sec. 817 as an amendment, so nothing in FY2024-FY2026 changed it.

**(a) Prohibition.** The Secretary of Defense may not *operate*, or *enter into or renew a contract for the procurement of*:
- (1) a covered UAS that:
  - (A) is **manufactured in a covered foreign country or by an entity domiciled in a covered foreign country**;
  - (B) uses **flight controllers, radios, data transmission devices, cameras, or gimbals** manufactured in a covered foreign country or by an entity domiciled there;
  - (C) uses a **ground control system or operating software developed** in a covered foreign country or by an entity domiciled there;
  - (D) uses **network connectivity or data storage located in or administered by** an entity domiciled in a covered foreign country;
- (2) a system made in a covered country, or by an entity domiciled there, for **detecting or identifying** covered UAS.

**(b) Contractor clause (added by Sec. 817).** On or after **1 Oct 2024**, DoD may not enter into, extend or renew a contract with an entity that **operates equipment from a "covered UAS company"** in the performance of a DoD contract.

**(c) Exemptions:** counter-UAS surrogate testing and training, and intelligence, electronic-warfare and information-warfare operations, testing, analysis and training. **(d) Waiver:** case-by-case national-interest waiver, certified to the defense committees.

**(e) Definitions:**
- **Covered foreign country:** People's Republic of China, Russian Federation, Iran, North Korea. The original 2019 text named **China only**; Sec. 817 added the other three. Hong Kong is part of the PRC. Commerce's ICTS ANPRM lists "PRC, incl. Hong Kong SAR" explicitly.
- **Covered UAS:** a UAS "and any related services and equipment".
- **Covered UAS company:** (A) DJI and its subsidiaries and affiliates; (B) any UAS producer or provider on Commerce's **Consolidated Screening List**; (C) any UAS producer or provider that is **domiciled in a covered country** or **subject to unmitigated foreign ownership, control or influence (FOCI)** by one, as determined under the National Industrial Security Program.
- Sec. 817(b) required a DoD implementing policy within 180 days, including due diligence and appeal processes. The DoD policy memo and any DFARS clause were **not reviewed (UNVERIFIED)**.

**What Sec. 817 did *not* do:** it added **no** new component categories. Data storage and network connectivity were already in the 2019 text as (a)(1)(D). Sec. 817's changes were the extra countries, the "covered UAS company" definition and the 1 Oct 2024 contractor clause.

**Wording that matters for triage:**
- *Hardware* (FC, radios, cameras, gimbals) is tested on **"manufactured in" OR "by an entity domiciled in"**. A US company building in China fails. A Chinese company building in Vietnam fails. A Taiwanese company building in Taiwan passes.
- *GCS and software* are tested on **"developed in / by an entity domiciled in"**, not on where they were manufactured. A Dell or HP laptop assembled in China is arguably fine as GCS hardware, because Dell and HP are US-developed and US-domiciled. A Lenovo laptop (China-domiciled) is arguably not. Separately, FY2026 NDAA Sec. 850 pushes DoD computers away from "Covered Chinese Entities". **Use a non-Lenovo/Huawei GCS laptop.**
- **The statute says nothing about subcomponents.** "Radio manufactured by…" is read at the level of the radio, not the chips inside it. See §3.4.

### 1.2 American Security Drone Act of 2023 (FY2024 NDAA, Pub. L. 118-31, Title XVIII Subtitle B, Secs. 1821-1833)
- **Who it binds:** executive agencies. Sec. 1823 bans procurement, Sec. 1824 bans operation (including contracted drone services) from **22 Dec 2025**, and Sec. 1826 bans buying with government purchase cards immediately. **Sec. 1825** bars federal funds "awarded through a contract, grant, cooperative agreement, or otherwise" from being used to procure or operate covered UAS from **22 Dec 2025**. Agencies such as DOE (Jan 2026 financial-assistance letter) and EPA now push this down to grantees, which includes universities.
- **Covered foreign entity:** an entity on a list kept by the **Federal Acquisition Security Council (FASC)** and published in SAM.gov. The statute lets the list include: CSL entities; entities under extrajudicial direction of a foreign government; entities DHS finds pose a national-security risk; entities domiciled in, or influenced or controlled by, the PRC or CCP (as DHS determines); and their subsidiaries and affiliates. **The list actually published is CSL entities only:** "does not include any other entities at this time" (SAM.gov announcement, last updated 13 Nov 2024). DJI has been on the Entity List, and so on the CSL, since Dec 2020.
- **Covered UAS:** a UAS (49 U.S.C. 44801 meaning) **"manufactured or assembled by"** a covered foreign entity. Sec. 1823 also reaches "associated elements" (comm links, control components) on a FASC/DOT element list. **No component-origin test like Sec. 848's.** FAR implementation: FAR 40.2 / clause **FAR 52.240-1** (interim rule 12 Nov 2024), "FASC-prohibited UAS = manufactured or assembled by" an ASDA-covered entity.
- **Sunset:** Secs. 1823-1825 expire **22 Dec 2028**.
- **For BONQ:** the students are the manufacturer and assembler, so ASDA is not triggered. The one exception would be a whole sub-assembly bought from a CSL-listed company. **Action:** run each BOM vendor through the trade.gov CSL search and keep the result. CSL results were **not run in this research**.

### 1.3 FY2024 NDAA Sec. 154: batteries (Pub. L. 118-31; 10 U.S.C. 4651 note prec.)
- From **1 Oct 2027**, DoD funds may not be obligated or spent to procure a battery **produced by** CATL, BYD, Envision Energy, EVE Energy, Gotion High-tech, or Hithium Energy Storage (and successors).
- "Produced by" means the entity **assembled or manufactured the final product**, or **provided a majority of the components** (Arnold & Porter summary of the enrolled text).
- A waiver is reported for research, evaluation, training, testing or analysis use (secondary; not checked against the enrolled text).
- **Relevance:** **Molicel P45B cells are made by E-One Moli (Taiwan)**, which is not a named entity. The pack assembler (US Upgrade Energy vs. Chinese Flywoo/Auline) does not matter under Sec. 154 unless it is one of the six named firms. Dev LiPos from CNHL/generic Chinese makers are not named entities either. Sec. 154 is entity-specific, not country-wide.

### 1.4 FY2026 NDAA (Pub. L. 119-60, enacted 18 Dec 2025)
- **No change to Sec. 848.** UAS provisions are industrial base and counter-UAS: Sec. 912 (JIATF-401), Sec. 914 (sUAS Industrial Base Working Group, SkyFoundry), Sec. 1707 and Secs. 8601-8606 (SAFER SKIES counter-UAS).
- **Sec. 842 → new 10 U.S.C. 4865 (advanced batteries):** DoD must buy batteries whose *functional cell components* (cathode, anode, separator, foils, electrolyte salts and so on) are not owned, sourced, refined or produced by a **foreign entity of concern** (42 U.S.C. 18741 meaning, plus the Sec. 154 entities).
  - Phase-in: new programs **1 Jan 2028**, standard batteries **1 Jan 2029**, existing programs 2031.
  - Exceptions: final assembly by a non-covered entity plus more than 95% of functional-component cost from non-covered sources plus no licensed covered technology.
  - Exclusions: phones, laptops, personal electronics, COTS maintenance items, and **batteries acquired for DoD RDT&E**.
  - **Relevance:** a pack of Taiwanese Molicel cells is the right direction. Cell-chemistry supply chains (cathode/anode materials) are mostly Chinese and cannot practically be traced by a student team.
- **10 U.S.C. 4872 (magnets):** DoD may not acquire NdFeB or SmCo magnets **melted or produced** in China, Russia, Iran or North Korea, or end items containing them. From **1 Jan 2027** this extends to magnet material **mined, refined, or separated** there. There are COTS and electronic-device exceptions; read the statute or DFARS 252.225-7052 before relying on them. **Relevance:** essentially every hobby BLDC motor uses Chinese NdFeB magnets. This touches **motors** only if the drone is delivered to DoD. Not a student-project constraint, but worth one line in the matrix.

### 1.5 FY2025 NDAA (Pub. L. 118-159)
- **Sec. 162:** sUAS supply-chain resiliency framework and strategy (10 U.S.C. 4871 note). No purchase prohibition.
- **Sec. 1709:** triggered automatic FCC Covered List placement of DJI and Autel communications and video-surveillance equipment and services. The FCC added them on **22 Dec 2025** (DA 25-1086).

### 1.6 FCC Covered List: foreign-produced UAS and "UAS critical components" (the broadest current rule)
- **22 Dec 2025, DA 25-1086:** following a White House interagency National Security Determination, the FCC added **"UAS and UAS critical components produced in a foreign country"** to the Covered List. Footnote: the category is construed to include only equipment capable of the Secure Networks Act Sec. 2(b)(2) functions.
- **"UAS critical components" (NSD Appendix B):** "includes but is not limited to" these, plus any associated software:
  - data transmission devices
  - communications systems
  - flight controllers
  - ground control stations and UAS controllers
  - navigation systems
  - sensors and cameras
  - **batteries and battery management systems**
  - **motors**
- **Test = place of production, any foreign country.** There is no China-only carve-out, so Taiwan, Japan and the EU are all "foreign". Company nationality is irrelevant.
- **Legal effect:** no **new** FCC equipment authorizations, and applicants must certify the equipment is not covered under 47 CFR 2.911. Previously authorized models remain legal to import, sell and use (FCC statement and Mayer Brown analysis). Separately, FCC rules effective **26 Dec 2025** (90 FR 53227, ET Docket 21-232) ban authorizing devices that contain *covered modular transmitters*, and create a process to **revoke prior authorizations** so import and marketing stop.
  - **PS Docket 26-189** (comments closed 2 Sep 2026) proposes cutting off imports of some previously authorized UAS hardware. Reported scope: thermal, LiDAR, spray, docking, and aircraft of 55 lb or more (secondary, dronexl).
- **Exemptions:**
  - **DA 26-22 (7 Jan 2026):** items on **DCMA's Blue UAS Cleared List and Framework**, and items qualifying as **Buy American "domestic end products"** (48 CFR 25.101(a)), until 1 Jan 2027.
  - **DA 26-761 (21 Jul 2026):** extended both to **1 Jan 2028**.
  - Conditional Approvals for foreign producers with an onshoring plan: DA 26-253 (Mar 2026) onward, latest **DA 26-1063 (2 Oct 2026)**.
  - **Toy drones** exempt (DA 26-588, 15 Jun 2026).
- **Relevance to BONQ:** none of this makes it illegal to buy or fly already-authorized foreign parts. Motors, ESCs, props and batteries don't carry FCC IDs at all. The practical effects are on **supply**: new foreign RC, telemetry and VTX models can't get FCC IDs. It also shapes **what "compliant" will mean to a defense-mirroring sponsor**, because the federal government now treats motors and batteries as critical components.

### 1.7 Commerce: ICTS rulemaking on UAS, and Section 232 tariffs
- **ICTS:** **ANPRM only**. "Securing the ICTS Supply Chain: Unmanned Aircraft Systems", 90 FR (3 Jan 2025), FR Doc. 2024-30209, docket BIS-2024-0058, comments closed 4 Mar 2025.
  - Foreign adversaries in scope: China incl. Hong Kong, Cuba, Iran, North Korea, Russia, and Venezuela's Maduro regime.
  - The ANPRM asked which components are "integral" (flight control, communications, onboard computers, software and so on).
  - A Federal Register API search (16 Oct 2026) found **no proposed or final ICTS UAS rule** after the ANPRM. The connected-vehicles rule of Jan 2025 is the likely template. **Not currently binding.**
- **Section 232 tariffs (secondary sources, dronexl and dronelife, Aug 2026):** a proclamation of **13 Aug 2026**, from an investigation opened 1 Jul 2025, imposes duties on imported UAS and Annex-1 "critical components":
  - **25%** base;
  - **100%** for drones over 25 kg, thermal imagers, docks, and certain components;
  - **15%** for EU, Japan, South Korea, Switzerland, Taiwan and similar origins, if substantially all content is from those countries or the US;
  - **10%** for the UK.
  - Effective **3 Sep 2026**; certain components **9 Feb 2027**.
  - **Not verified against the Annex text.** This is a **cost** issue (imported Chinese motors and FCs get pricier), not a compliance rule.

### 1.8 Pending: FY2027 NDAA (not law as of 16 Oct 2026)
- **Senate S. 4784, Sec. 847** (SASC reported 15 Jun 2026, S. Rept. 119-127). It would expand Sec. 848 to cover **communications devices, navigation systems, sensors, batteries, motors, and electronic speed controllers** made in China. **One year after enactment** it would also reach drones containing **subcomponents or raw materials** sourced, processed or made in China (Covington / Inside Government Contracts, Sep 2026; Holland & Knight, Jul 2026).
- **Senate Sec. 811:** a new 10 U.S.C. ch. 390 "covered items" (UAS, specified batteries and others) effective 1 Jan 2028, applied to subcontracts **at any tier**, with reliance on supplier certifications allowed.
- **House H.R. 8800** (passed 22 Jul 2026), **Sec. 1803:** a 10 U.S.C. 4872 rewrite that tightens magnet and rare-earth rules.
- **Implication:** a sponsor that mirrors DoD will likely treat motors, ESCs, batteries, GNSS and the rangefinder as covered within about a year. Design for that now where the cost is tolerable.

### 1.9 State law (possible actual binding constraint on a public university)
Several states restrict *state agencies*, which often includes public universities, from buying or operating drones from Chinese or "covered foreign" manufacturers:
- **Florida** (Fla. Stat. 934.50, approved-manufacturer list);
- **Arkansas** (Act 525 of 2023);
- **Connecticut** (2025 law; purchase ban from 1 Oct 2026 for agencies and contractors);
- **Tennessee** and others are pending or enacted (secondary sources; **UNVERIFIED** per state).

These usually target the *drone manufacturer*, not components. **Ask the university's risk/purchasing office** whether a state rule applies.

---

## 2. How compliance is demonstrated in practice

### 2.1 Blue UAS (now run by DCMA, not DIU)
- **Transfer confirmed:** a Hegseth memo of 10 Jul 2025 ordered the move. DIU transferred the list and assets to **DCMA's Unmanned Systems-Experimental Command (US-X), Palmdale CA, on 3 Dec 2025**, ahead of the 1 Jan 2026 deadline. DIU remains a partner.
- **Current portal:** **https://bluelist.appsplatformportals.us/** (the URL the FCC cites), with **/Cleared-List/** and **/Framework/** pages. DIU's announcement also names **bluelist.dcma.mil**. The Power Pages site renders client-side, so this research could not read the list rows; check it in a browser.
- **Blue UAS Cleared List:** complete *aircraft systems* that passed NDAA (Sec. 848/817, ASDA) supply-chain review plus cybersecurity review.
  - Since Jul 2025, **AUVSI Green UAS**-certified platforms are added automatically.
  - Third-party **Recognized Assessors** (MTSI, AUVSI, Dark Wolf Solutions) run assessments against the Blue UAS checklist, and the government makes the listing decision.
  - There is also a smaller **Blue UAS Select** tier for priority military needs and systems holding a DoD ATO.
- **Blue UAS Framework:** a list of *components and software* (FCs, radios, cameras, GNSS, ESCs, sensors, payloads, GCS and similar). In DIU's words: "interoperable, NDAA compliant UAS components and software", "critical components, sub-components, modules & software", cyber-tested and approved for use with Blue UAS platforms.
  - Vendors submit through the portal ("Submit Your Product"), and an assessor or government review follows.
  - Table columns on the portal: Date Added, Name, Part Number, Manufacturer, Component, SubComponent, Provisional.
- **Why it matters for BONQ:**
  - A Framework listing is the **strongest evidence** a part can have. It is government-reviewed, not self-declared.
  - Since Jan 2026 it is also what **exempts a component from the FCC Covered List** (until 1 Jan 2028).
  - A student-built aircraft **cannot get on the Cleared List** without an assessor engagement. It can, however, be built **entirely from Framework parts** for the Tier-A categories. That is the defensible claim: "built from Blue UAS Framework components; other parts documented."

### 2.2 Vendor self-certification letters ("NDAA compliance statement / declaration")
- These are the most common evidence. Typical form:
  - "Product X complies with FY20 NDAA Sec. 848 / FY23 Sec. 817 / ASDA";
  - manufacturer domicile;
  - final assembly location;
  - sometimes a per-component country-of-origin table (e.g. Freefly's "NDAA Component Origin Compliance" sheets; CubePilot's NDAA declaration).
- These are **self-declared**. Nobody audits them unless the item is on Blue UAS. Treat them as **acceptable evidence for Tier A only if they name the place of manufacture, not just the HQ**.
- "NDAA compliant" on a motor, prop, battery or ESC listing is **marketing**: no law currently requires those parts to be "NDAA compliant". At most it is a statement of origin that is useful for Tier B.
- Red flags:
  - a statement that cites only "designed in USA";
  - one that is silent on manufacturing location;
  - one that comes from a reseller rather than the manufacturer;
  - one issued by a Hong Kong or Shenzhen entity under a Western brand.

### 2.3 Country-of-origin documentation
- Keep the CBP country-of-origin marking (label or packaging), the invoice or packing list origin, and the FCC ID grantee and address (fccid.io / FCC EAS) for radios. FCC grantee codes show *who* certified, not where it was made.
- Under customs rules, "origin" means substantial transformation, which usually happens at PCB assembly. That is the practical reading of "manufactured in" for Sec. 848.

### 2.4 "Made in covered country" vs. "company domiciled in covered country": worked cases
| Case | Sec. 848 (FC/radio/camera/gimbal) | FCC Covered List (all critical components) |
|---|---|---|
| US company, made in USA | Compliant | Not covered |
| **US company, made in China** (e.g. a US brand built by a Shenzhen CM) | **Covered** ("manufactured in") | Covered (foreign-produced) unless Blue/Buy-American exempt |
| **Chinese company, made in Vietnam/Malaysia** | **Covered** ("entity domiciled in") | Covered (foreign-produced) |
| US-incorporated subsidiary of a Chinese parent, made in USA | Text says "domiciled", so arguably not covered. FOCI test in "covered UAS company" plus Blue UAS practice treat it as **covered**. **Treat as covered.** | Not covered (US-produced) |
| **Taiwanese company, made in Taiwan** (e.g. Molicel, many PCB houses) | **Compliant** (Taiwan is not a covered country) | Covered (foreign-produced) unless exempt. Only matters for new FCC authorizations. |
| Taiwanese/EU company, made in China | **Covered** (manufactured in China) | Covered |
| Hong Kong company or HK manufacturing | **Covered** (part of PRC) | Covered |
| Open-source software with Chinese contributors (ArduPilot, QGC, Mission Planner) | Generally treated as **not covered**: project governance is US/AU/international, not "developed by an entity domiciled in" China. **UNVERIFIED** that any is formally Framework-listed. | n/a for open source |

### 2.5 Chinese subcomponents inside an otherwise compliant part
- **The current law is silent.** Sec. 848 reads "flight controllers … manufactured in / by". In practice, compliance is judged at the level of the named component: the PCBA manufacturer's domicile and place of assembly.
- Commodity ICs, passives, connectors and bare PCBs are generally not traced in vendor declarations.
- Blue UAS reviews do look at "sub-components" for the critical function: the RF chipset, MCU, and the firmware's provenance.
- **Common gotchas for this BOM:**
  - **ExpressLRS** receivers and transmitters run on **Espressif ESP8285/ESP32** MCUs. Espressif is a Shanghai-domiciled company. The RF chip is Semtech (US). A US-assembled ELRS receiver passes the statutory test, but a strict sponsor might object to the Espressif MCU.
  - The **QMC5883L** compass (QST Corp, Shanghai) is common on cheap GNSS modules. u-blox (Switzerland) GNSS chips are fine.
  - STM32 MCUs (ST, Swiss/French; fabbed in EU/Asia) and TDK InvenSense or Bosch IMUs are fine.
- **Forward risk:** Senate FY2027 Sec. 847 would explicitly reach subcomponents and raw materials one year after enactment. That is unworkable at the chip level for hobby-grade parts, which is why Tier A should prefer **Blue UAS Framework** items: the vendor carries the subcomponent burden.

---

## 3. Per-BOM-category coverage table

Legend: **EXPLICIT** = named in the law's text. **ARGUABLE** = reasonable reading could include it, or named only in a non-NDAA regime. **NOT** = not covered.

| BOM category | Sec. 848/817 (DoD) | ASDA (fed agencies/funds) | FCC Covered List (all foreign-produced) | Other current law | Pending FY27 (S. 4784 §847) | Recommended tier |
|---|---|---|---|---|---|---|
| Flight controller | **EXPLICIT** ("flight controllers") | Only if FC maker/assembler of whole UAS is FASC-listed | **EXPLICIT** | — | already covered | **A** |
| ESC (4-in-1) | NOT (not named; an FC+ESC *stack* puts the FC board in A) | NOT | ARGUABLE (not named; list is "not limited to") | — | **would be added** | **B** |
| Motors | NOT | NOT | **EXPLICIT** ("motors") | 10 USC 4872 NdFeB magnets (DoD deliverables; mined/refined test from 1 Jan 2027) | **would be added** | **B** |
| Props | NOT | NOT | NOT | — | not listed | C |
| Battery (cells + pack/BMS) | NOT | NOT | **EXPLICIT** ("batteries and BMS") | **FY24 §154** (CATL/BYD/Envision/EVE/Gotion/Hithium, DoD funds, 1 Oct 2027); **10 USC 4865** FEOC cell components (DoD, 2028+, RDT&E excluded) | **would be added** | **B** (cells: avoid the six named entities, which is a hard rule if DoD-funded after Oct 2027) |
| Companion computer (Pi 5) | ARGUABLE: it commands the FC in GUIDED mode, and its Wi-Fi makes it a "data transmission device"/control element. Treat as A. | NOT | ARGUABLE ("flight controllers"/"data transmission", "associated software") | FY26 §850 (DoD computers; not this use) | — | **A** (treat as covered) |
| Camera (Pi Cam 3) | **EXPLICIT** ("cameras") | NOT | **EXPLICIT** ("sensors and cameras") | — | already covered | **A** |
| Gimbal | **EXPLICIT** (none on BONQ) | — | — | — | — | A (n/a) |
| GNSS + compass | NOT under strict text (not FC/radio). ARGUABLE if the module has a CAN/DroneCAN MCU. Most sponsors treat it as A. | NOT | **EXPLICIT** ("navigation systems") | — | **would be added** | **B+** (strongly prefer compliant; cheap to fix) |
| Rangefinder (lidar) | NOT | NOT | ARGUABLE/EXPLICIT ("sensors") | — | **would be added** ("sensors") | **B** |
| RC receiver | **EXPLICIT** ("radios", "data transmission devices") | NOT | **EXPLICIT** | — | covered | **A** |
| RC transmitter | **EXPLICIT** ("radios"; also "ground control system") | NOT | **EXPLICIT** ("UAS controllers") | — | covered | **A** |
| Telemetry radio (air + ground) | **EXPLICIT** ("radios", "data transmission devices") | NOT | **EXPLICIT** | — | covered | **A** |
| Servo (payload latch) | NOT | NOT | NOT named (actuator) | — | not listed | C |
| BECs (Pi BEC, servo BEC) | NOT | NOT | NOT named | — | not listed | C |
| Connectors, wire, caps | NOT | NOT | NOT | — | subcomponent/raw-material clause *could* reach them later | C |
| Flight firmware (ArduPilot) | **EXPLICIT** ("operating software", test = *developed* by) | — | "associated software" | — | covered | **A** (open-source; document governance) |
| GCS software (Mission Planner/QGC) | **EXPLICIT** ("ground control system or operating software") | — | "ground control stations" | — | covered | **A** (document) |
| GCS laptop | ARGUABLE (part of "ground control system"; test = *developed* by). **Avoid Lenovo/Huawei**; Dell/HP/Apple OK. | NOT | ARGUABLE | FY26 §850 (DoD computer buys) | — | **A-lite** |
| Data storage/cloud (microSD, logs, any cloud sync) | **EXPLICIT** ("data storage located in or administered by" a covered entity). Mainly cloud/services. No Chinese cloud apps. | — | — | — | — | A for cloud/services; C for the physical microSD (prefer Samsung/SanDisk/Kingston) |
| Charger / watt meter / LiPo bags | NOT (ground support, not "UAS related equipment" in practice). **Note:** a Wi-Fi/app-connected charger is better avoided. | NOT | NOT | — | not listed | C |

---

## 4. What the capstone team should do

1. **Get the sponsor's definition in writing.** Ask Dassault: "Do you require (a) FY20 NDAA §848/§817 + ASDA for the named components only, (b) Blue UAS Framework components where available, or (c) no covered-country origin for *all* flight hardware?" Default to the tiered standard below if they don't specify. **Unknown:** whether the sponsorship agreement has any flow-down clause. It almost certainly has none legally, because neither the team nor Dassault is buying this for DoD.
2. **Adopt the tiered standard:**
   - **Tier A (hard requirement = legal minimum, done strictly):** FC, companion computer, camera, RC RX/TX, telemetry radios, flight firmware, GCS software and laptop, any cloud or data service. No manufacture in CN/HK/RU/IR/KP and no CN/HK/RU/IR/KP-domiciled maker. Evidence: a Blue UAS Framework listing (preferred), or a manufacturer's NDAA declaration naming the place of manufacture, plus COO marking.
   - **Tier B (best effort; mirrors FCC "critical components" and the pending FY27 list):** GNSS/compass, ESC, motors, battery cells and pack, rangefinder. Prefer non-covered origin. If a covered-origin part is kept for cost or performance, record it as a **documented deviation** with the price delta and a named compliant alternative. Hard rule regardless: **no cells from CATL, BYD, Envision, EVE, Gotion or Hithium.**
   - **Tier C (record only):** props, servo, BECs, connectors, wire, caps, charger, watt meter, bags, microSD.
3. **Keep a compliance matrix** (spreadsheet, versioned in the repo) with one row per part number. Columns:
   - part, function, tier, legal basis (e.g. "§848(a)(1)(B) radio");
   - manufacturer legal name, HQ/domicile, place of final manufacture (PCBA);
   - critical subcomponents (MCU, RF IC, sensor IC) and their makers;
   - Blue UAS listing (Y/N, URL, date checked, screenshot/PDF);
   - vendor NDAA letter (PDF saved in repo, date);
   - COO evidence (photo of label/invoice);
   - FCC ID (radios);
   - CSL search result (date);
   - determination (Compliant / Deviation / Non-compliant), reviewer, date.

   Re-check Blue UAS listings before any design review, because the list is dynamic and now on a new DCMA portal.
4. **Phrase the claim carefully.** Do not write "NDAA certified" or "Blue UAS". Write: "Built to FY20 NDAA §848 (as amended by FY23 §817) component-origin requirements; Tier-A components are Blue UAS Framework-listed or vendor-declared; Tier-B origin documented." Only DCMA can put an aircraft on the Cleared List.
5. **Watch list until the end of the project:**
   - FY2027 NDAA conference outcome (Senate §847: motors, ESCs, batteries, nav, sensors, subcomponents);
   - FCC PS Docket 26-189 (import cut-offs);
   - Commerce ICTS UAS proposed rule;
   - Sec. 232 component tariffs effective 9 Feb 2027 (cost).

---

## 5. One-paragraph recommendation

BONQ is not legally bound by any "NDAA" drone rule. Sec. 848/817 binds DoD and its contractors, ASDA binds federal agencies and federal-fund recipients and keys on the drone's manufacturer (the students), and the FCC Covered List only blocks new equipment authorizations. The sponsor almost certainly wants a BOM that a defense customer would accept, so build to that. Meet **FY20 NDAA §848 strictly** for everything the statute names: flight controller, companion computer (treat it as a control/data device), camera, RC receiver and transmitter, telemetry radios, flight and GCS software, and a non-Lenovo GCS laptop. That means no part manufactured in, or by a company domiciled in, China/Hong Kong, Russia, Iran or North Korea, with **Blue UAS Framework (now DCMA)** listings preferred and manufacturer declarations naming the factory location as the fallback. Then go **best-effort** on the categories the FCC already calls "critical components" and the Senate FY2027 NDAA would add: GNSS/compass first (cheap to fix), then ESC, motors, battery and rangefinder. Never use cells from the six Sec. 154 battery makers, and record every remaining China-origin Tier-B part as a priced, justified deviation. Treat props, servo, BECs, connectors and the charger as record-only. Keep the dated evidence matrix described in §4, and get the sponsor to confirm the tiering in writing.

---

## Sources (primary first)
- Sec. 848 as amended (current text, 10 U.S.C. 4871 note): https://www.govinfo.gov/content/pkg/USCODE-2023-title10/html/USCODE-2023-title10-subtitleA-partV-subpartI-chap385-subchapIII-sec4871.htm ; pre-amendment (China-only) text: https://www.govinfo.gov/content/pkg/USCODE-2021-title10/html/USCODE-2021-title10-subtitleA-partV-subpartI-chap385-subchapIII-sec4871.htm ; amendment credits: https://www.law.cornell.edu/uscode/text/10/4871
- Pub. L. 116-92 (FY2020 NDAA): https://www.congress.gov/116/plaws/publ92/PLAW-116publ92.pdf ; Pub. L. 118-31 (FY2024 NDAA incl. §154 and ASDA): https://www.congress.gov/118/plaws/publ31/PLAW-118publ31.pdf ; Pub. L. 118-159 (FY2025): https://www.congress.gov/118/plaws/publ159/PLAW-118publ159.pdf ; Pub. L. 119-60 (FY2026): https://www.congress.gov/119/plaws/publ60/PLAW-119publ60.pdf
- ASDA FAR implementation (interim rule 12 Nov 2024): https://www.govinfo.gov/content/pkg/FR-2024-11-12/html/2024-26061.htm ; FAR 40.2 text (mirror): https://www.customsmobile.com/regulations/expand/title48_chapter1_part40_subpart40.2_section40.202-7 ; FASC list announcement: https://sam.gov/announcements/american-security-drone-act-covered-foreign-entity-list ; ASDA statutory summary: https://jrupprechtlaw.com/american-security-drone-act-of-2023/ ; DOE grant flow-down letter (Jan 2026): https://www.energy.gov/sites/default/files/2026-01/AL%202026-01-FAL%202026-04-OTL%202026-02%20Prohibition%20on%20Acquiring%20UAS%20from%20Covered%20Foreign%20Entities%20under%20FA%20and%20Other%20Awards%201.15.26.pdf
- FY2024 §154 batteries: https://www.arnoldporter.com/en/perspectives/advisories/2023/12/fy24-ndaa-navigating-expanded-restrictions ; 10 U.S.C. 4865 (FY2026 §842): https://www.law.cornell.edu/uscode/text/10/4865 ; 10 U.S.C. 4872 magnets: https://www.law.cornell.edu/uscode/text/10/4872
- FY2026 NDAA summary: https://www.crowell.com/en/insights/client-alerts/the-fy-2026-national-defense-authorization-act
- FCC: DA 25-1086 (22 Dec 2025): https://docs.fcc.gov/public/attachments/DA-25-1086A1.pdf ; DA 26-22 (7 Jan 2026): https://docs.fcc.gov/public/attachments/DA-26-22A1.pdf ; DA 26-761 (21 Jul 2026): https://docs.fcc.gov/public/attachments/DA-26-761A1.pdf ; DA 26-1063 (2 Oct 2026): https://docs.fcc.gov/public/attachments/DA-26-1063A1.pdf ; Covered List: https://www.fcc.gov/supplychain/coveredlist ; FAQ: https://www.fcc.gov/covered-list-faqs-uas-and-uas-critical-components ; equipment-authorization rule 90 FR 53227: https://www.federalregister.gov/documents/2025/11/25/2025-21001 ; analysis: https://www.mayerbrown.com/en/insights/publications/2026/01/foreign-produced-uas-and-critical-components-added-to-fccs-covered-list
- Commerce ICTS UAS ANPRM: https://www.federalregister.gov/documents/2025/01/03/2024-30209/securing-the-information-and-communications-technology-and-services-supply-chain-unmanned-aircraft ; Sec. 232 tariffs (secondary): https://dronexl.co/2026/08/15/trump-drone-tariffs-section-232/
- Blue UAS → DCMA: https://www.diu.mil/latest/dius-blue-uas-list-to-transition-to-dcma ; https://insideunmannedsystems.com/blue-uas-moves-out-of-diu-to-dcma/ ; portal: https://bluelist.appsplatformportals.us/Cleared-List/ and https://bluelist.appsplatformportals.us/Framework/ ; Framework definition: https://www.diu.mil/blue-uas/framework ; Jul 2025 changes (Green UAS, assessors): https://dronelife.com/2025/07/17/diu-expands-blue-suas-list-to-include-green-suas-platforms-clarifies-certification-pathways/
- FY2027 NDAA pending: https://www.insidegovernmentcontracts.com/2026/09/mapping-china-in-the-national-defense-authorization-act-for-fy-2027-part-i-the-expanding-acquisition-perimeter/ ; https://www.hklaw.com/en/insights/publications/2026/07/drones-and-national-security-what-to-expect-from-congress ; S. 4784: https://www.congress.gov/bill/119th-congress/senate-bill/4784/text
- Vendor-declaration examples: https://freeflysystems.com/wp-content/uploads/2025/03/Alta-X-NDAA-Bundle-950-00164-NDAA-Component-Origin-Compliance-2024.pdf

**Not verified in this pass:**
- DoD's Sec. 817(b) implementing policy / any DFARS clause;
- the exact Sec. 154 waiver wording;
- the Sec. 232 Annex-1 component list;
- Blue UAS list rows (the portal needs a browser);
- CSL screening of the BOM vendors;
- state-law status for the team's university.
