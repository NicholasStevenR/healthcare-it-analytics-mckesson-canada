# Project 2: Hospital Formulary Medication Adherence & High-Alert Medication Analytics
**Organization:** McKesson Canada
**Analyst:** Nicholas Steven | nicholassteven@dal.ca | github.com/nicholasstevenr

---

## Business Context

McKesson Canada's Hospital Pharmacy Solutions division supplies pharmaceutical distribution, pharmacy management information systems (McKesson PharmacyRx, formerly Meditech Pharmacy), and clinical decision support services to 80+ Canadian hospital pharmacies. A central analytics domain for McKesson Canada's Hospital Solutions team is medication safety performance -- specifically the degree to which hospital formulary management and drug distribution systems support adherence to hospital formulary restrictions and the safe management of high-alert medications (ISMP Canada High-Alert Medication List: anticoagulants, concentrated electrolytes, opioids, insulin, chemotherapy, neuromuscular blocking agents). McKesson Canada's analytics mandate in this domain covers: (1) formulary adherence rate -- the proportion of medication orders written for agents on the hospital's approved formulary (vs. non-formulary orders requiring individual physician justification and pharmacy P&T Committee approval), which McKesson Canada tracks through PharmacyRx order processing data as the primary formulary management KPI; and (2) high-alert medication prescribing error rate -- the proportion of high-alert medication orders identified as a prescribing error (dose error, route error, drug-allergy interaction, duplicate therapy) by the McKesson PharmacyRx clinical decision support (CDS) engine, which constitutes the primary medication safety outcome metric in McKesson Canada's hospital pharmacy performance reporting.

---

## Analytical Approach

### Chart 2 (Left): Hospital Formulary Adherence Rate XmR (24 Months)

**Method -- XmR:**
- X-bar = 88.4% of medication orders written for formulary-approved agents across 12 Ontario hospital pharmacy accounts using McKesson PharmacyRx; MR-bar = 2.24%
- sigma = MR-bar/1.128 = 1.99%
- UCL = min(100, 88.4 + 3(1.99)) = 94.4% | LCL = max(0, 88.4 - 3(1.99)) = 82.4%

**OOC Events (3):**
- Month 4: Below LCL (81.2% formulary adherence) -- COVID emergency formulary expansions: Ontario hospital P&T Committees issued emergency formulary additions for COVID-related medications (hydroxychloroquine, azithromycin, remdesivir under compassionate use, low-molecular-weight heparin at VTE prophylaxis doses) that were not yet in PharmacyRx formulary databases; physicians ordered these agents as non-formulary until McKesson Canada's pharmacy informatics team updated all 12 accounts' PharmacyRx formulary databases; adherence fell below LCL for 6 weeks
- Month 13: Above UCL (95.8% adherence) -- McKesson PharmacyRx formulary decision support upgrade: McKesson Canada deployed PharmacyRx version 8.2 featuring integrated therapeutic substitution suggestions (when a physician orders a non-formulary agent, PharmacyRx auto-generates a formulary-equivalent substitution order for pharmacist review and co-signing); therapeutic substitution acceptance rate reached 68% within 3 months; formulary adherence rose above UCL for 4 months
- Month 21: Below LCL (80.8% adherence) -- Novel COVID antiviral formulary lag: Pfizer's Paxlovid (nirmatrelvir/ritonavir) received Health Canada emergency approval; Ontario's COVID Therapeutics Task Force distributed prescribing guidance before McKesson Canada's pharmacy informatics team could update PharmacyRx formulary databases at all 12 accounts; physicians ordered Paxlovid as non-formulary for 4 weeks; adherence fell below LCL until PharmacyRx formulary update completed

**Formulary Non-Adherence by Category (Month 24):**
- Novel/emergency agents (COVID, orphan): 38.4%
- Non-formulary branded (formulary generic available): 28.4%
- Restricted-use agents (oncology, anti-infective): 18.4%
- Other non-formulary: 14.8%

### Chart 2 (Right): High-Alert Medication Prescribing Error Rate p-Chart (24 Months)

**Objective:** Monitor the proportion of high-alert medication orders (anticoagulants, concentrated electrolytes, opioids, insulin, chemotherapy, NMBA) flagged as a prescribing error by McKesson PharmacyRx CDS -- the primary ISMP Canada medication safety metric for McKesson Canada's hospital pharmacy accounts and a required reporting element in Accreditation Canada medication safety ROPs.

**p-Chart Parameters:**
- p-bar = 2.84% of high-alert medication orders flagged as a prescribing error by PharmacyRx CDS
- n = 4,200 high-alert medication orders/month across 12 hospital accounts
- UCL = 2.84 + 3*sqrt(2.84*97.16/4200) = 3.57% | LCL = max(0, 2.84 - 3*sqrt(2.84*97.16/4200)) = 2.11%

**OOC Events (3):**
- Month 5: Above UCL (4.12% error rate) -- COVID anticoagulation protocol complexity + LMWH dosing variation: COVID-associated coagulopathy (CAC) protocols required therapeutic-dose LMWH (enoxaparin) at a range of weight-based doses not previously in PharmacyRx CDS dose-range tables; physicians entering body-weight-adjusted LMWH doses triggered CDS alerts as apparent dose errors; PharmacyRx flagged 284 legitimate COVID LMWH orders as errors in the first 6 weeks; McKesson Canada's pharmacy team updated CDS dose tables for COVID anticoagulation protocols at all 12 accounts
- Month 14: Below LCL (1.84% error rate) -- PharmacyRx CDS v8.2 ISMP High-Alert Medication rule update: McKesson Canada deployed 24 new ISMP Canada-based CDS rules for high-alert medications (NMBA look-alike sound-alike alerts, insulin unit/mL conversion checks, concentrated potassium chloride ward-level access restrictions); the new rules prevented prescribing errors that had previously reached the pharmacist verification stage; actual prescribing error rate fell below LCL for 3 months confirming that the CDS rule expansion reduced real errors, not just alert volume
- Month 22: Above UCL (3.88% error rate) -- Chemotherapy order set migration: 3 Ontario cancer centres migrated from paper-based chemotherapy order sets to electronic chemotherapy order entry in PharmacyRx; the initial electronic order sets had dose rounding and BSA calculation methodology discrepancies compared to the oncology pharmacy's manual verification process; PharmacyRx CDS flagged 420+ chemotherapy orders as dose errors during the 6-week transition period; McKesson Canada's pharmacy informatics team resolved all order set discrepancies within 8 weeks

---

## Key Findings

1. **PharmacyRx therapeutic substitution suggestion (Month 13) drove above-UCL formulary adherence with 68% acceptance rate:** The above-UCL adherence from auto-generated formulary substitution suggestions confirms that physician formulary awareness -- not formulary content -- was the primary non-adherence driver; McKesson Canada should position PharmacyRx therapeutic substitution as the primary formulary management ROI feature for hospital P&T Committee stakeholders, quantifying cost avoidance from non-formulary reduction.
2. **Emergency formulary additions (Months 4 and 21) create systematic below-LCL adherence gaps whenever PharmacyRx database updates lag Health Canada approvals:** Both below-LCL adherence events were database lag failures, not physician non-compliance; McKesson Canada must implement a Health Canada NOC/emergency approval monitoring feed that triggers automatic PharmacyRx formulary update workflows within 48 hours of any Health Canada drug approval or Ontario ODB formulary addition.
3. **PharmacyRx CDS v8.2 ISMP rule expansion (Month 14) produced a below-LCL error rate -- the only such event in the dataset:** The only below-LCL high-alert prescribing error rate came from ISMP-based CDS rule expansion, confirming that evidence-based rule implementation -- not physician education -- is the fastest pathway to prescribing error reduction; McKesson Canada should benchmark all hospital PharmacyRx CDS rule sets against the ISMP Canada High-Alert Medication list annually and proactively update under-performing sites.
4. **Electronic chemotherapy order set migration (Month 22) creates a predictable transition-period error surge:** Above-UCL error rate from order set discrepancies during the electronic migration confirms that paper-to-electronic transition periods require parallel verification validation (running electronic and paper order sets in parallel for 2-4 weeks before full electronic cutover); McKesson Canada should include parallel verification periods as a mandatory step in all PharmacyRx chemotherapy order entry implementations.

---

## Tools & Standards

Python (numpy, matplotlib), McKesson PharmacyRx v8.2 pharmacy management information system, therapeutic substitution suggestions, clinical decision support (CDS) rules engine, ISMP Canada High-Alert Medication List, Accreditation Canada medication safety ROPs, Ontario ODB formulary management, Health Canada NOC/emergency approval monitoring, COVID anticoagulation protocols (LMWH/enoxaparin CAC), BSA chemotherapy dose calculation, SPC (XmR + p-chart)
