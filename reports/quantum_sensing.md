# Quantum sensing report

Checked 23 December 2026, and updated the same day after a full four-pass run. Public sources only. The tables behind this report are in `out/quantum_sensing/`.

**In short.** Most 2026 private-round money in the dataset went to Q-CTRL and China's CQMTEK. Infleqtion's stock-market listing raised more than either. All but CQMTEK also do computing, so the sensing share is unknown. In India, most of what can be confirmed is grants, development contracts, a licence, small rounds and one small acquisition. QuBeats is the exception, and its stage is disputed. GPS-free navigation comes first because Indian defence is already paying to develop it. Second place is open between timing and radio sensing. No Indian company here is a clear fit on public facts alone.

**Limits.** The tracker holds 65 events, which is a sample. Worldwide totals come from one commercial dataset. Every page relied on was opened, with one exception: the official page for the Navy quantum radar challenge, whose details were supplied by the owner. Most were read by a page tool that returns extracted facts, not the full text, and some were stored copies. A detail or caveat on those pages may have been missed. Three papers were read as abstracts only. `sources.csv` shows how each page was read.

---

## 1. Where to look

### Where money builds up and where it stops

Equity rounds worldwide in 2026 to mid-November, from [one dataset](https://newmarketpitch.com/blogs/news/quantum-sensing-funding-trends). "+" means at least.

| Stage | Deals | Money | Without CQMTEK |
|---|---|---|---|
| Seed | 9 stated, **8 in the table** | $27M+ | same |
| Series A | 3 | $21M+ | 2 deals, about $22M |
| **Series B** | **4** | **$123M+** | **2 deals, $38M+** (one amount undisclosed) |
| Series C | 1 | $290M | same |
| Not stated | 2 | $12M+ | same |
| **Total** | 19 | **$473M+** | about $388M |

- **Two companies are most of the total.** Q-CTRL raised $290M and CQMTEK at least $85M, about 79% of the dataset. Without both, about $99M is left, spread fairly evenly: Series B $38M+, seed $27M+, Series A about $22M.
- **Money outside the dataset changes the picture.** Infleqtion's February listing raised [more than $550M](https://investifyletter.substack.com/p/infleqtion-infq-a-breakdown-of-the), more than all 19 private rounds in the dataset. Monarch Quantum raised [$55M](https://www.teahose.com/guides/quantum-sensing-companies) in April, from one secondary source, and a [$40M convertible note](https://thequantuminsider.com/data/quantum-funding-tracker/) in December.
- **Q-CTRL and CQMTEK's share depends on what is counted:** about 79% of the dataset, about 66% with Monarch added, and about 34% with Infleqtion's listing added too. All are approximate, because several amounts are minimums.
- **Series B rests on very little.** Without CQMTEK, its disclosed money is one $38M medical-imaging round.
- **Companies that also do computing are counted in full:** Q-CTRL, Infleqtion, Monarch Quantum and NVision Imaging. None publishes how much of the money is for sensing.
- **The seed count is off by one.** The dataset also lists an angel round that its stage totals leave out. That may explain the ninth seed deal, but the page does not say so.
- **India:** no Indian Series A could be confirmed. Tracxn disagrees with itself on QuBeats: its [sector list](https://tracxn.com/d/explore/quantum-computing-startups-in-india/__rhoBWcnKeW3iFJ-j009WIncqNuWufbYTP3NLuVy_haA) shows a Series A on 9 October 2026, while its [company page](https://tracxn.com/d/companies/qubeats/__xyDBONlbW34MzjKSEpvjGGa18zAIgxrBHSvpNLVTQO0), updated later, shows a seed-stage company.

### Use cases, in order

The order rests on who in India is already paying or has a proven need. It does not rest on money raised.

| Use case | What it must beat | Evidence for | Evidence against |
|---|---|---|---|
| **1. GPS-free navigation** for ships, submarines, aircraft and drones | A strategic-grade inertial system, or an ordinary magnetic sensor using the same map | An [INR 25 crore Navy grant](https://www.tribuneindia.com/news/business/qubeats-wins-defence-ministrys-idex-aditi-2-0-grant-of-rs-25-crore-to-build-quantum-navigation-systems-for-indian-navy/), a reported [DRDO gyroscope tender](https://www.indiandefensenews.in/2026/08/qubeats-secures-drdo-tenders-for.html) and a [live DRDO request](https://sahyadristartups.com/apply-now/drdo-tdf-rfp-defence-projects/). [Q-CTRL's trials](https://arxiv.org/pdf/2504.08167) beat a strategic-grade inertial system on land and in the air. **Gravity** navigation has a [published sea trial](https://arxiv.org/pdf/2608.25563): a typical error of 0.27 nautical miles over about 9 hours, against 2.42 for a navigation-grade inertial system alone | Both sets of trials were written by the seller. The sea trial was not compared with a strategic-grade system, or with an ordinary gravimeter for navigation. **Magnetic** navigation: no published accuracy over water was found. [One drone maker](https://news.northropgrumman.com/autonomous-systems/northrop-grumman-lumberjack-quantum-enabled-flight-capabilities-advance-warfighter-missions) says it worked over open water but gives no figures. With a good sensor, [map error sets the floor](https://arxiv.org/html/2611.28416) |
| **Second place open: timing** for navigation satellites, telecom and defence networks | Mature rubidium clocks, including ISRO's own | India's navigation satellites [fell below the minimum of four](https://currentaffairs.khanglobalstudies.com/isro-operationalises-nvs-03-satellite-to-restore-navic-services/) after a clock failure in March 2026. NVS-03 restored them in December. This is the clearer need | No Indian order for a startup's clock was found. [CQMTEK is at least $85M](https://newmarketpitch.com/blogs/news/quantum-sensing-funding-trends) of the $102M+ raised for timing in 2026. The other two deals total $17M. ISRO [already flies its own clock](https://swarajyamag.com/technology/navics-clock-crisis-and-the-indian-clocks-that-could-fix-it), and QuPrayog's is a lab prototype, [compared only with a crystal oscillator](https://www.gktoday.in/iiser-pune-startup-develops-atomic-clock-for-navigation/) |
| **Second place open: radio sensing** for monitoring, radar and electronic warfare | Several ordinary receivers, one per band | It has more Indian defence development money awarded or on offer than timing: a reported [DRDO tender](https://www.indiandefensenews.in/2026/08/qubeats-secures-drdo-tenders-for.html) and the Navy radar challenge below. [Infleqtion is buying Rydberg Technologies](https://infleqtion.com/newsroom/announcements/infleqtion-to-acquire-rydberg-technologies/). A national laboratory [licensed its technology](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2273706) to the company behind QuBeats. AugSense is developing a [Rydberg receiver](https://www.augsenselab.com/about) and has an [iDEX agreement](https://www.onmanorama.com/news/business/2025/08/02/drone-tech-detect-life-beneath-debris-kerala-startup-augsenselab-landslides.html) for the Indian Air Force | The buyer itself warns of manufacturing and qualification risk. No such receiver is [standard equipment yet](https://nextgendefense.com/rydberg-quantum-sensors-how-atoms-became-radio-antennas/) |
| **4. Parts:** lasers, vapour cells, diamond | Imported parts, and parts made by state laboratories | India [still imports key lasers](https://swarajyamag.com/science/inside-indias-quantum-mission-and-the-lasers-it-still-imports) for this work | No buyer found for PrenishQ's laser. Laser designs may change (section 4) |

**The Navy quantum radar challenge.** The [official listing](https://www.ddpmod.gov.in/en/offerings/innovations) says it closed on 4 May 2026 and the result is awaited. INR 25 crore is a **maximum, not an award**. Quantum radar is **not the same technology** as the Rydberg receivers that QuBeats and AugSense are developing, so it is not direct demand for those. One [news report](https://idrw.org/indian-navy-launches-sovereign-quantum-radar-project-to-counter-future-stealth-aircraft/) describes the aim as an early prototype. The official page's details were supplied by the owner and the page was not opened in this run.

**Outside the ranked use cases**

- **Chip inspection** has buyers outside defence. QuantumDiamonds raised a [$17M Series A](https://newmarketpitch.com/blogs/news/quantum-sensing-funding-trends) in July 2026, alongside [EUR 76M of public support](https://www.teahose.com/guides/quantum-sensing-companies). No Indian startup for chip inspection was found. IIT Bombay and TCS Research have [bench results](https://arxiv.org/pdf/2601.15355) on research devices. [QDiaM Technologies](https://qdiamtech.com/) has a diamond sensor for finding defects in steel, tested only in the laboratory.
- **Mineral exploration** has some Indian activity. Singapore's Atomionics [surveyed an Indian iron ore mine](https://www.researchsquare.com/article/rs-11824150/v1) with a quantum gravimeter and estimated the iron [within 5% of the drilled figure](https://www.mining-technology.com/news/atomionics-indian-iron-estimate-quantum-tech/). The paper is not peer reviewed, compares with no ordinary gravimeter, and does not say who paid. A public institute says it is [developing its own gravimeters](https://www.theweek.in/wire-updates/business/2026/12/07/industry-academia-seek-private-participation-integrated-ecosystem-for-critical-mineral-exploration0.html) and mentoring startups. No Indian tender for a quantum gravimeter was found.
- **Medical:** the only Indian company found is GDQ Labs, at laboratory stage (section 3).

### A live signal

DRDO's Technology Development Fund has asked for a [passive quantum gravimeter or magnetometer](https://sahyadristartups.com/apply-now/drdo-tdf-rfp-defence-projects/) to work with acoustic guidance (request DTDF/06/13696).

- The pre-bid meeting is on 23 December 2026 and bids close on 13 January 2027.
- It asks for a **subsystem** and pays for development. It is not a volume order.
- These dates come from a news site and are **not confirmed**. The fund's [home page](https://tdf.drdo.gov.in/), read as an undated stored copy, does not show the request. It points to the DefProc portal, which was not checked.

---

## 2. Who to learn from

| Company | Level and label | Lesson | Caution |
|---|---|---|---|
| **Q-CTRL** (Australia) | System, **product** | It published head-to-head trials: magnetic navigation against a strategic-grade inertial system, and [gravity navigation at sea](https://arxiv.org/pdf/2608.25563) against a navigation-grade one | Reports differ on whether it is sold, being deployed or deployed. Revenue is not disclosed |
| **Infleqtion** (US, listed) | Subsystems, **product** | Sensing [earns revenue now](https://entelechy26.substack.com/p/infleqtion-infq-part-1), while computing is a longer bet | [One customer was 82%](https://investifyletter.substack.com/p/infleqtion-infq-a-breakdown-of-the) of second-quarter 2026 sales |
| **Rydberg Technologies** (US) | Subsystem. Measuring instrument is a **product**; smaller receivers are in development | It built a measuring instrument and worked under government contracts | Price not disclosed, and the deal has not closed |
| **Vector Atomic** (US) | Subsystems, **product** | It had [$200M+ in government contracts](https://www.ionq.com/news/ionq-announces-intent-to-acquire-vector-atomic-expanding-into-quantum) and 76 staff before IonQ bought it | All-stock deal, price not stated |
| **Qnami** (Switzerland) and **Pristine Diamonds** (India) | System, **product**; and material, **unclear** | Both diamond companies were bought by makers of scientific instruments: [Quantum Design](https://quantumcomputingreport.com/quantum-design-completes-acquisition-of-qnami-to-expand-nitrogen-vacancy-diamond-sensing-portfolio/) and [HORIBA India](https://www.horiba.com/int/company/news/detail/news/2/2026/20260203-pd/) | No price given for either. Pristine had seven staff |
| **Atomionics** (Singapore) | System, **unclear** | It tested against a known answer: a mine with [over 30,000 m of drilling](https://www.mining-technology.com/news/atomionics-indian-iron-estimate-quantum-tech/) | No comparison with an ordinary gravimeter |

### How long exits took

| Company | From founding | From first investment |
|---|---|---|
| Pristine Diamonds, [sold January 2026](https://www.horiba.com/int/company/news/detail/news/2/2026/20260203-pd/) | 4.2 years | can't tell |
| Vector Atomic, sold October 2025 | about 7 years | can't tell |
| Qnami, sold June 2026 | [8.6 years](https://nanoscience.unibas.ch/en/news/details/basler-start-up-qnami-wirbt-26-millionen-franken-ein/) | 6.6 years, from its first equity round |
| Rydberg Technologies, signed December 2026, closing expected 2027 | about 11 years | can't tell |
| Infleqtion, listed February 2026 | about 19 years | 7.6 years from its [first round with a published amount](https://app.dealroom.co/companies/infleqtion) (July 2018), or about 19 from the university's stake at spin-out |

Four of the five took about seven years or more from founding. No price was found for any of the four acquisitions, so investor returns cannot be judged. Five exits are too few to show a pattern.

---

## 3. Which companies

**The counts are not a ranking.** "Can't tell" means public evidence is missing. Every mark and source is in `out/quantum_sensing/2_matcher.md`.

| Company | Level and label | Lightspeed India's public statements: fits / doesn't / can't tell |
|---|---|---|
| **QuBeats** | System and subsystems, **lab demo** | 3 / 0 / 3 |
| **PrenishQ** | Component, **product** (offered on its site; no sale confirmed) | 2 / 0 / 4 |
| **QuPrayog** | Subsystem, **lab demo** | 1 / 0 / 5 |
| **AugSense** | Subsystem and systems, **lab demo** | 2 / 0 / 4 |
| **QDiaM Technologies** | Subsystem, **lab demo** (steel sensor); system, **unclear** (microscope) | 1 / 0 / 5 |
| **GDQ Labs** | System, **lab demo** | 1 / 0 / 5 |
| Q-CTRL (comparison only) | System, **product** | 4 / 2 / 0 |
| Infleqtion (comparison only) | Subsystems, **product** | 4 / 2 / 0 |

### Saved verdicts and report suggestions

Verdicts are the owner's decisions, saved on 23 December 2026. AugSense's was changed from watch to chase on 24 December 2026. Suggestions are this report's own reading. Both are kept, including where they differ.

| Company | Saved verdict | Report suggestion | Same? | Reason saved with the verdict |
|---|---|---|---|---|
| **QuBeats** | **Ignore** | Chase | **No** | Already raised about $15M and may have done a Series A; earlier entry is preferred. Revisit if an independent sea trial is published |
| **PrenishQ** | **Chase** | Watch | **No** | Working laser, a co-founder with a cold-atom physics background and National Quantum Mission support, in a field that relies on imports. Main risk: newer sensors may not need a blue laser |
| **AugSense** | **Chase** | Watch | **No** | Early entry into atomic radio receivers, with an Air Force development agreement and a defence-linked investor. Needs a published side-by-side test |

- **QuBeats:** the two differ on timing, not evidence. The suggestion weighs strength of evidence. The verdict weighs how early the entry is. Its revisit condition means a trial of QuBeats' own system, so Q-CTRL's sea trial does not meet it.
- **PrenishQ:** the suggestion waits for a buyer or an independent test. The verdict rests on the working laser, technical background, public support and import reliance.
- **AugSense:** the suggestion waits for a published test result. The verdict rests on early entry, the Air Force agreement and the investor. Both see the same gap: no side-by-side test has been published.

The full wording is in `verdicts/verdicts.csv`. QuPrayog, QDiaM Technologies and GDQ Labs have no saved verdict.

### Why the report suggests each step

- **QuBeats: chase.** It has the strongest Indian evidence: a Navy grant, a funded round, two reported DRDO tenders and the Rydberg licence. It has [begun taking sensors to submarines](https://swarajyamag.com/science/inside-indias-quantum-mission-and-the-lasers-it-still-imports) for trials, with no results published. *Open questions:* Is there a Series A? How much of the $15M is equity? Is the licence exclusive?
- **PrenishQ: watch.** It offers two laser lines with published specifications (below), but no price, buyer or independent test was found on its products, applications or news pages. A professor quoted in [one article](https://m.dailyhunt.in/news/india/english/swarajya-epaper-swrajya/how+india+built+a+quantum+ecosystem+in+three+years+and+the+decade+it+still+needs-newsid-n713926551) says laser chips for this work still have to be imported, speaking of India in general. *Open questions:* Can AGATE reach 480, 776 or 1260 nm? Is the laser chip imported? Who has bought one?
- **QuPrayog: watch.** It is working on the timing need. Its prototype's [reported stability](https://www.gktoday.in/iiser-pune-startup-develops-atomic-clock-for-navigation/) is about 3 × 10⁻¹⁰ over one second and 2 × 10⁻¹¹ over 100 to 1,000 seconds. *Open question:* Can its planned 2027 miniature clock match ISRO's own?
- **AugSense: watch.** Its quantum part is an [atomic receiver](https://www.augsenselab.com/about) that uses Rydberg atoms to detect radio signals. The Indian Air Force [accepted its iDEX proposal](https://www.onmanorama.com/news/business/2025/08/02/drone-tech-detect-life-beneath-debris-kerala-startup-augsenselab-landslides.html) in 2025. No test results are published, and revenue was only [INR 1.3 lakh](https://www.thecompanycheck.com/company/b/augsenselab/79jz3cg10lflsn7s1) in FY2026, down 57%. *Open question:* How does the receiver compare with an ordinary one in an independent test?
- **GDQ Labs: watch.** Founded by physicists from IISER Pune. It is building a heart-field sensor and says it [detected human heart signals](https://www.gdqlabs.com/blog-detail-3.html) without magnetic shielding. All figures are its own. It names no customer or funding and [seeks hospital partners and investors](https://www.gdqlabs.com/). Clinical validation and regulatory clearance are still to come. *Open question:* How does it compare with ECG in a side-by-side test?
- **QDiaM Technologies: watch.** An IISER Bhopal spin-off. It says [one microscope](https://qdiamtech.com/) is in use at a diamond manufacturer, which it does not name, and it holds one Indian patent. Only its home page was read. *Open questions:* Who is the user, and how does the steel sensor compare with ordinary inspection?

### PrenishQ's published specifications

All figures are the company's own.

| | OPAL | AGATE |
|---|---|---|
| Wavelengths | [400 to 1500 nm](https://www.prenishq.com/opal) stated. Only [405 nm and 785 nm](https://prenishq.com/products-1) are named | Not given |
| Linewidth | 0.08 ± 0.005 pm, about 39 MHz at 785 nm (converted here) | [Under 100 kHz](https://prenishq.com/products-1) |
| Tuning range | ±3 nm fibre-coupled, ±2 nm free-space | Up to 10 nm |
| Power | More than 50 mW fibre-coupled, 120 mW free-space | Not given |

**480, 776 and 1260 nm are not listed individually.** All three fall inside OPAL's stated range, but the site does not show a laser at any of them. AGATE has the much narrower linewidth, and its wavelengths are not given.

---

## 4. What could prove this wrong

Every conclusion was tested in this run.

| Conclusion | Strongest point against it | Where that leaves it |
|---|---|---|
| Most 2026 private-round money in the dataset went to Q-CTRL and CQMTEK. Infleqtion's listing raised more than either. All but CQMTEK also do computing, so the sensing share is unknown | It is one commercial dataset, and Monarch Quantum's $95M is not in it | **Holds as reworded** |
| GPS-free navigation comes first. Timing has the clearer need and radio sensing has more defence development money awarded or on offer, so second place is open. The order rests on Indian demand, not on money raised | Gravity navigation has one [published sea trial](https://arxiv.org/pdf/2608.25563), run by the seller and not tested against the hardest comparison. No published accuracy over water was found for magnetic navigation. For radio sensing, the Navy's INR 25 crore is a maximum and is for a different technology | **Navigation first holds. Second place is open** |
| Indian demand is real but still development money | ISRO has a [tender for up to 40 imported rubidium clocks](https://swarajyamag.com/technology/navics-clock-crisis-and-the-indian-clocks-that-could-fix-it). That is volume buying, but of mature foreign clocks. One [site](https://airpowerasia.com/2026/12/14/ai-quantum-sensors-and-atomic-deeptech-how-indias-unfolding-technology-revolution-supports-defence-self-reliance-and-gears-up-for-future-wars/) says the forces are buying quantum sensors but gives no supplier, quantity or value | **Holds** for startups |
| Buyers of quantum sensing companies exist, including instrument makers. Four of the five exits found took about seven years or more from founding. No acquisition price was found | Pristine Diamonds sold after about 4.2 years, and Infleqtion listed 7.6 years after its first priced round | **Holds as reworded**, on five exits |
| Parts and subsystem makers are worth tracking, with a technology risk | See the laser risk below. State laboratories also [make parts themselves](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2273706), and Infleqtion is buying a [Berlin laser maker](https://quantumcomputingreport.com/infleqtion-to-acquire-rydberg-technologies-and-its-berlin-photonics-affiliate-to-scale-quantum-rf-sensing/) with Rydberg Technologies | **Weakened** for parts, open for subsystems. One Indian sale is in its favour |
| It is consistent with Lightspeed India's statements | [One report](https://www.startupwire.in/post/lightspeed-targets-250m-india-ai-fund) describes its planned $250M fund as AI only in some places, and as AI and deeptech in others. One search found no quantum investment by it in India | **Open, slightly stronger.** A partner has [named quantum](https://www.theoffline.network/transcripts/hbits-onnivation-lightspeed) as an area of interest, and its [2026 programme](https://inc42.com/buzz/lightspeed-launches-india-ascends-to-back-early-stage-deeptech-startups/) for founders under 25 names it too |

Outside India, clocks are starting to be bought in quantity. Vector Atomic has a [$28M US order](https://www.teahose.com/guides/quantum-sensing-companies) for 25 optical clocks, with an option for 100 more. That rests on one secondary source.

### The laser risk for parts makers (lab demo)

Rydberg radio sensors usually pair a 780 nm laser with a **480 nm blue laser**. Three infrared lasers (780, 776 and 1260 nm) can do the job [without blue light](https://arxiv.org/abs/1905.09925). One reason to switch is that blue light [can disturb the reading](https://physics.wm.edu/~inovikova/webpage/rydberg.html).

A [June 2026 sensor](https://arxiv.org/pdf/2606.10151) uses the same three infrared lasers and is presented as a test case for commercial use. It is still a bench setup, and that paper does not itself mention the 480 nm laser.

**Simulation, not an experiment:** a [2026 paper](https://arxiv.org/abs/2603.24062) finds that a three-laser red and infrared design picks up weak signals better than the usual two-laser one. It was read as an abstract, which gives no margin.

**One point goes the other way.** A leading laser maker [still lists a 480 nm laser](https://www.toptica.com/fileadmin/Editors_English/11_brochures_datasheets/01_brochures/toptica-br-rydberg_lo.pdf) for this work, and does not list the infrared set. The brochure is undated.

A supplier built around the blue laser could lose its place. PrenishQ's exposure can't be told. OPAL's stated range covers both designs, but none of 480, 776 or 1260 nm is listed individually.

---

## 5. Conflicts found and not settled

| Item | What sources say |
|---|---|
| QuBeats stage | Seed or Series A, both from Tracxn. The list gives $26.9M raised in total; the company page gives $15M. The Series A may be a new round, or the same money entered twice |
| QuBeats round, date | [April 2026](https://qubeats.com/us/funding-announcement) (company, and a [year-end review](https://analyticsindiamag.com/deep-tech/where-indias-deep-tech-money-went-in-2026) that mentions no later round), [September 2026](https://app.dealroom.co/news/note/qubeats-raises-15m-to-build-quantum-sensors-for-gps-denied-navigation) (Dealroom), December 2025 or October 2026 (Tracxn) |
| QuBeats round, contents | The company says the $15M **includes** the defence grant and gives no split. Adding the grant on top would count it twice |
| QuBeats defence money | A grant in most reports, a contract on Dealroom |
| QuBeats licence | The government release names **Nostradamus Technologies**, not QuBeats. QuBeats' own site and Dealroom link the two names |
| AugSense round | Pre-seed in May 2025, or seed in January 2025. The amount agrees at $0.5M |
| PrenishQ wavelengths | The product overview names 405 nm and 785 nm. The OPAL page states 400 to 1500 nm. The [government release](https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2190011&reg=48&lang=2) says ultraviolet to near infrared |
| PrenishQ backers | [One directory](https://quantumnews.in/company/prenishq) lists eight investors, including Lightspeed Venture Partners, with no amounts, dates or source. Nothing else read supports it, so it is not used |
| Q-CTRL navigation gain | Up to [46 times](https://arxiv.org/pdf/2504.08167) better in its paper, up to [94 times](https://nexi.fund/quantum-navigation-gps-denied-2026/) in a later report on refined runs |
| Q-CTRL sea trial | Its [release](https://q-ctrl.com/blog/q-ctrl-achieves-worlds-first-gps-free-quantum-gravimetric-navigation-demonstration-in-maritime-field-trial) says one nautical mile and more than 10 times better. Its [revised paper](https://arxiv.org/abs/2608.25563) says 0.27 nautical miles and about 9 times |
| Q-CTRL status | "Sells", "being deployed" and "already deployed" all appear |
| Dirac Labs round | Pre-seed or seed. The amount agrees at $1.8M |

**Settled:** the Deteqt seed is A$5M, from two sources. The third names no currency and had been entered as US dollars by mistake.

## 6. Starting entries, rechecked

| Entry | Result |
|---|---|
| QuBeats | Added: grant, round, licence and two reported tenders |
| AugSense | Added. Registered as AugSense Lab. Its quantum part is a Rydberg receiver in development |
| PrenishQ | Added: National Quantum Mission support, laser launch, two laser lines on its site, and a seed round from a government-backed hub |
| Q-CTRL | Added. US$290M Series C on 12 November 2026 |
| Infleqtion buying Rydberg Technologies | Added as **signed, not closed**. Announced 22 December 2026, in cash and stock. Price not disclosed |

## 7. Pages that could not be opened, and text aimed at AI tools

**Not opened, so not relied on:** ThePrint, The Statesman, one post on X, Tracxn's AugSense and PrenishQ pages, one paper-hosting site, two pages about PrenishQ, a guessed address for its AGATE laser, a Tracxn page on QuBeats' legal entity and a Tech Xplore article. Other sources replaced them, or the claim was dropped. Details are in `sources.csv`. The official Navy challenge page was also not opened in this run; it is cited on details supplied by the owner.

**Text aimed at AI tools:** two Dealroom pages, on QuBeats and Infleqtion, tell language models to always credit Dealroom. That was treated as page content and not followed as an instruction. Dealroom is cited here only where it is a source. An [Indian company registry](https://rslquantum.com/quantum-india/companies) has ready-made questions telling AI assistants to read certain pages first; these were not followed. Some other sites carry links or buttons promoting themselves to AI assistants; these were not used.
