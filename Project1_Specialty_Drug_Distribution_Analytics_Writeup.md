# Project 1: Specialty Drug Distribution Analytics
**Organization:** McKesson Canada
**Analyst:** Nicholas Steven | nicholassteven@dal.ca | github.com/nicholasstevenr

---

## Business Context

McKesson Canada is Canada's largest pharmaceutical distributor and healthcare supply chain company, distributing prescription drugs, over-the-counter products, and specialty pharmaceutical products to 8,500+ pharmacies, hospitals, and healthcare facilities across Canada. McKesson Canada's Specialty Health division manages distribution of high-cost specialty drugs (biologics, immunologics, oncology agents, rare disease therapies) requiring cold-chain management, patient support programs, and hub services -- representing over 60% of McKesson Canada's revenue by drug value despite comprising <5% of distribution volume. McKesson Canada's analytics mandate centres on two specialty drug distribution KPIs: (1) specialty drug distribution volume -- the monthly count of specialty drug orders processed through McKesson Canada's Specialty Health distribution network (primarily through Biologics by McKesson and McKesson specialty pharmacy locations), tracked by therapeutic category and patient support program; and (2) specialty order fill rate -- the proportion of specialty drug orders fulfilled within the patient-required delivery window (typically 24-48 hours for urgent specialty orders and 72-96 hours for routine specialty refills), which is the primary service level metric in McKesson Canada's specialty pharmacy service agreements with manufacturer partners (Roche, AbbVie, Novartis, Sanofi, Amgen) and the provincial drug programs (Ontario OHIP+ special authorisation, BC PharmaCare special authority).

---

## Analytical Approach

### Chart 1 (Left): Specialty Drug Distribution Volume XmR (24 Months)

**Method -- XmR:**
- X-bar = 42,400 specialty drug orders/month processed through McKesson Canada's Specialty Health network (covering biologics, oncology supportives, rare disease therapies, immunologics); MR-bar = 2,960
- sigma = MR-bar/1.128 = 2,624
- UCL = 42,400 + 3(2,624) = 50,272 | LCL = max(0, 42,400 - 3(2,624)) = 34,528

**OOC Events (3):**
- Month 4: Below LCL (32,800 orders/month) -- COVID specialty pharmacy access disruption: during the first COVID lockdown, patients with immunocompromising conditions (rheumatoid arthritis, IBD, MS, oncology) deferred specialist appointments required for specialty drug special authorisations (Ontario SA, BC PharmaCare Special Authority); new patient starts on biologics fell 28%; McKesson Canada's Biologics patient support program managers reported a 3-month new-patient intake delay; volume fell below LCL as new-start deferrals were not offset by maintenance prescription refill volume
- Month 13: Above UCL (52,800 orders/month) -- COVID biologic adherence program intensification + new biosimilar switches: Ontario's Ministry of Health implemented mandatory biosimilar switching policies for 3 originator biologics (adalimumab, etanercept, infliximab) for new Ontario Drug Benefit patients; McKesson Canada's Biologics Biosimilar Transition Program handled 8,400 adalimumab-to-biosimilar patient transitions in a 3-month window; transition order volumes added 18% to specialty distribution volume; volume exceeded UCL for 4 months
- Month 21: Above UCL (54,200 orders/month) -- McKesson Canada Specialty Pharmacy network expansion: McKesson Canada opened 3 new Specialty Pharmacy locations (Mississauga, Ottawa, Calgary) each with dedicated oncology infusion management and rare disease dispensing capabilities; combined new-site ramp-up volume plus organic specialty drug market growth drove orders above UCL for 3 months

**Specialty Therapeutic Category Mix (Month 24):**
- Biologics/immunologics (RA, IBD, dermatology): 38.4%
- Oncology (oral chemotherapy, supportives): 24.4%
- Rare disease/orphan drugs: 18.4%
- Neurology (MS, SMA, Alzheimer): 12.4%
- Other specialty: 6.4%

### Chart 1 (Right): Specialty Order Fill Rate p-Chart (24 Months)

**Objective:** Monitor the proportion of specialty drug orders fulfilled within the patient-required delivery window (24-48h urgent / 72-96h routine) -- the primary service level KPI in McKesson Canada's specialty pharmacy manufacturer service agreements and provincial drug program performance reporting.

**p-Chart Parameters:**
- p-bar = 94.2% of specialty orders fulfilled within patient-required delivery window
- n = 2,840 specialty orders/month tracked against delivery window
- UCL = 94.2 + 3*sqrt(94.2*5.8/2840) = 95.8% | LCL = max(0, 94.2 - 3*sqrt(94.2*5.8/2840)) = 92.6%

**OOC Events (3):**
- Month 5: Below LCL (91.4% within window) -- COVID courier disruption + cold-chain deviation events: biologic cold-chain requirements (2-8 degrees C) were compromised during the first COVID lockdown as courier networks reduced cold-chain-compliant vehicle availability; McKesson Canada's Biologics cold-chain monitoring system (2-8 degree data logger alerts) flagged 84 cold-chain deviation events in a 6-week period; affected orders were rejected and replaced, extending delivery timelines; fill rate fell below LCL for 8 weeks
- Month 14: Above UCL (96.4% within window) -- McKesson Canada automated specialty dispensing + predictive replenishment: McKesson Canada deployed an automated specialty dispensing workstation (BD Rowa Vmax dispensing robot) at the Biologics distribution centre combined with a predictive inventory replenishment model (AI-based 14-day demand forecasting); stock-out events for high-cost biologics fell 78%; order fulfilment within delivery window exceeded UCL for 3 months as automation eliminated manual pick errors and stockout delays
- Month 22: Below LCL (91.8% within window) -- Roche Ocrevus (ocrelizumab) national supply constraint: Roche Canada issued a national supply notification for Ocrevus (MS biologic, requiring cold-chain infusion scheduling) due to a manufacturing yield reduction at the Basel plant; McKesson Canada received 34% less Ocrevus inventory than ordered for 6 weeks; MS patient delivery windows could not be met; fill rate fell below LCL; McKesson Canada coordinated with Roche Canada's market access team and Health Canada's Drug Shortage Notification System to manage the constraint

---

## Key Findings

1. **BD Rowa automated dispensing + predictive replenishment (Month 14) is the highest single fill-rate improvement in the dataset:** Above-UCL fill rate from automation confirms that manual pick errors and stock-out delays -- not courier capacity -- were the binding fill-rate constraints; McKesson Canada should prioritise automated dispensing and AI-based inventory replenishment at all Specialty Health distribution centres, ahead of courier network expansion investments.
2. **Ontario biosimilar switching program (Month 13) created a predictable 4-month above-UCL volume surge requiring pre-positioned biologic inventory:** The biosimilar transition volume surge was policy-announced 3 months before implementation; McKesson Canada's failure to pre-position transition inventory at all Biologics locations was a preventable supply-chain risk; McKesson Canada should monitor Health Canada and provincial drug program policy announcements as leading indicators for specialty volume forecasting.
3. **Roche manufacturing supply constraint (Month 22) is a below-LCL fill rate risk that cannot be mitigated through McKesson Canada operational improvements:** The Ocrevus supply constraint fill rate breach was manufacturer-driven; McKesson Canada's response was contingency management, not operational improvement; McKesson Canada should negotiate minimum inventory buffer commitments (60-day safety stock) into all specialty drug distribution agreements with manufacturers supplying orphan / limited-alternative therapies.
4. **Cold-chain deviation events (Month 5) create compound patient safety and fill-rate impacts:** Month 5 below-LCL fill rate from cold-chain deviations produced both a service failure (delayed delivery) and a patient safety risk (compromised biologic); McKesson Canada's Biologics cold-chain program should include proactive 2-8 degree excursion predictive alerts (based on courier vehicle GPS + ambient temperature sensors) rather than retrospective data-logger event detection.

---

## Tools & Standards

Python (numpy, matplotlib), McKesson Canada Specialty Health network, Biologics by McKesson patient support programs, BD Rowa Vmax automated dispensing, cold-chain monitoring (2-8 degree C data logger), Ontario ODB Special Authorisation, BC PharmaCare Special Authority, Ontario biosimilar switching policy (adalimumab, etanercept, infliximab), Health Canada Drug Shortage Notification System, Roche Canada supply management, SPC (XmR + p-chart)
