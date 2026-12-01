# 4.2–4.7 Lynch Syndrome, MMR/MSI & Lynch-Like Syndrome

!!! abstract "Study Status"
    - **Status:** [ ] Not Started | [ ] In Progress | [ ] Completed
    - **Primary References:** **NCCN Guidelines: Genetic/Familial High-Risk Assessment — Colorectal, Endometrial, Esophageal, and Gastric** (v2024–2025); Prospective Lynch Syndrome Database (PLSD, Dominguez-Valentin et al., *Genet Med* 2020/2023); Seppälä TT et al. EHTG/ESCP European Guidelines for Lynch Syndrome (*Br J Surg* 2021); GeneReviews: *Lynch Syndrome*.

## 4.2. Nonpolyposis Colorectal Cancer Syndrome (Lynch Syndrome)

### 1. Core Concepts
- **Mechanism / Principle:** **Lynch Syndrome** (formerly HNPCC, OMIM #120435; population prevalence ~1:279!) is the most common hereditary colorectal and endometrial cancer predisposition syndrome, accounting for ~3% of all colorectal cancers (CRC) and ~3% of endometrial cancers. It follows **autosomal dominant inheritance** caused by germline loss-of-function variants in one of four **DNA Mismatch Repair (MMR)** genes (*MLH1*, *MSH2*, *MSH6*, *PMS2*) or 3'-end deletions of ***EPCAM*** (which epigenetically silence the adjacent *MSH2* promoter via transcriptional read-through methylation!). Somatic inactivation of the remaining wild-type allele disables post-replication mismatch repair, driving hypermutability (**Microsatellite Instability-High, MSI-H**), accelerated adenoma-to-carcinoma progression (~1–3 years vs. ~10 years in sporadic CRC!), and abundant neoantigens conferring **dramatic responsiveness to PD-1/PD-L1 immune checkpoint inhibitors** (pembrolizumab, dostarlimab, nivolumab)!
- **Associated Genes / Markers / Algorithms:** Classic clinical criteria (**Amsterdam II** and **Revised Bethesda Guidelines**) miss ~25–50% of Lynch carriers—hence **Universal Tumor Screening** (MMR IHC and/or MSI testing on **100% of newly diagnosed colorectal and endometrial cancers**, plus increasingly gastric/sebaceous/urothelial cancers) is now standard of care! Quantitative risk calculator: **PREMM5** ($\ge 2.5\%$ threshold triggers germline panel testing). **Biallelic** germline MMR variants cause **Constitutional Mismatch Repair Deficiency (CMMRD)**—a devastating pediatric syndrome featuring café-au-lait macules (mimicking NF1!), childhood brain tumors, T-cell lymphomas, and teenage GI polyposis/CRC!
- **Key Clinical or Technical Pearls:** **Muir-Torre syndrome** is a clinical variant of Lynch syndrome (predominantly *MSH2*) combining internal visceral malignancies with **sebaceous adenomas/carcinomas or keratoacanthomas**; **Turcot syndrome** combines Lynch (or FAP) with primary brain tumors (glioblastoma in Lynch vs. medulloblastoma in FAP!). **Aspirin chemoprevention** (CAPP2 trial: 600 mg/day, with CAPP3 refining optimal lower dosing) significantly reduces long-term CRC incidence in Lynch carriers!

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Universal tumor MMR IHC/MSI on every CRC and endometrial cancer; direct germline multigene panel for any CRC $<50$ years, synchronous/metachronous Lynch-spectrum tumors, sebaceous neoplasms, or PREMM5 $\ge 2.5\%$.
- **Workflow / Result Interpretation:** Surveillance intensity and surgical prevention are **strictly GENE-SPECIFIC** per NCCN 2024–2025 & PLSD data (*MLH1/MSH2* carry dramatically higher risks than *MSH6/PMS2*!).

## 4.3. Immunohistochemical Study of DNA Repair Proteins

### 1. Core Concepts
- **Mechanism / Principle:** MMR proteins operate in **obligate functional heterodimers**: **MutL$\alpha$ = MLH1 + PMS2** and **MutS$\alpha$ = MSH2 + MSH6**. Crucially, **MLH1 and MSH2 are the stabilizing primary partners**—when MLH1 is lost, PMS2 degrades too; when MSH2 is lost, MSH6 degrades too! Conversely, loss of PMS2 or MSH6 alone leaves its primary partner intact (because MLH1 can pair with MLH3/PMS1, and MSH2 can pair with MSH3!).
  - **Loss of MLH1 + PMS2:** Most often **SPORADIC *MLH1* promoter hypermethylation** (~75–80% of MLH1-deficient CRCs!) vs. germline *MLH1* Lynch syndrome $\rightarrow$ **Mandatory reflex triage:** in **CRC**, test ***BRAF* V600E** (positive in ~60–70% of sporadic hypermethylated CRCs; **virtually excludes Lynch!**) and/or ***MLH1* promoter methylation**! (Note: in **endometrial cancer**, *BRAF* V600E is NOT present—go **straight to *MLH1* promoter methylation**!).
  - **Loss of MSH2 + MSH6:** Strongly predicts germline ***MSH2*** (or ***EPCAM*** 3' deletion) $\rightarrow$ direct germline testing!
  - **Isolated loss of MSH6:** Strongly predicts germline ***MSH6***!
  - **Isolated loss of PMS2:** Strongly predicts germline ***PMS2*** (or rarely a missense *MLH1* variant that preserves MLH1 protein staining while failing to bind PMS2!).
- **Associated Genes / Markers / Algorithms:** 4-antibody tumor IHC panel (MLH1, PMS2, MSH2, MSH6) with internal positive nuclear staining in adjacent stromal lymphocytes/crypts.
- **Key Clinical or Technical Pearls:** **Pitfall in neoadjuvant-treated rectal cancer:** Pre-operative chemoradiation can cause artifactual loss of **MSH6** staining on post-treatment specimens—always perform MMR IHC on the **pre-treatment diagnostic biopsy**!

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** First-line universal screening on FFPE tissue of every colorectal and endometrial carcinoma (fast, inexpensive, and directly pinpoints which gene is defective!).
- **Workflow / Result Interpretation:** Always confirm intact internal stromal nuclear control; follow the MLH1-loss reflex algorithm (*BRAF* V600E / *MLH1* methylation) carefully—and remember **rare germline *MLH1* constitutional epimutation** can still occur in very young (<50 yr) *MLH1*-methylated, *BRAF*-wild-type patients, warranting blood methylation/germline testing!

## 4.4. Microsatellite Instability Study

### 1. Core Concepts
- **Mechanism / Principle:** **Microsatellite Instability (MSI)** is the functional genomic fingerprint of MMR deficiency: failure to repair DNA polymerase slippage across repetitive mononucleotide/dinucleotide tracts produces widespread insertions/deletions (frame shifts) throughout tumor DNA.
  - **PCR-based MSI:** Traditionally evaluated the Bethesda panel (2 mononucleotide + 3 dinucleotide markers) or the superior **Promega 5-mononucleotide quasimonomorphic panel** (*BAT-25, BAT-26, NR-21, NR-24, MONO-27*). Classification: **MSI-High (MSI-H)** = instability in $\ge 2/5$ markers ($\ge 30\%$); **MSI-Low (MSI-L)** = 1/5 markers (managed clinically as MSS); **Microsatellite Stable (MSS)** = 0/5 markers.
  - **NGS-based MSI** (e.g., MSISensor, MANTIS across hundreds of loci) simultaneously measures MSI status and **Tumor Mutational Burden (TMB)** during somatic tumor profiling.
- **Associated Genes / Markers / Algorithms:** Tumor-agnostic FDA approval of **pembrolizumab** (and dostarlimab) for unresectable/metastatic **MSI-H / dMMR** solid tumors regardless of tissue of origin, plus **100% clinical complete response** rates reported with neoadjuvant PD-1 blockade in locally advanced dMMR rectal cancer!
- **Key Clinical or Technical Pearls:** **IHC and MSI are complementary (~95% concordant):** ~5% of Lynch tumors (especially missense *MLH1* variants preserving antigenicity!) show **intact IHC yet are MSI-H**, while ***MSH6*-deficient tumors** (especially endometrial!) can occasionally appear **MSS or MSI-L** on dinucleotide panels because MSH6 primarily repairs single-base/mononucleotide mismatches—making **mononucleotide panels + 4-protein IHC** ideal!

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Universal CRC/endometrial Lynch screening (parallel or reflex to IHC), immunotherapy eligibility across advanced solid tumors, and resolving discordant IHC results.
- **Workflow / Result Interpretation:** Remember **5-fluorouracil (5-FU) single-agent adjuvant chemotherapy** lacks benefit (and may be detrimental) in Stage II **MSI-H/dMMR** colon cancer, which carries an inherently superior prognosis!

## 4.5. MLH1 and PMS2 Genes

### 1. Core Concepts
- **Mechanism / Principle:**
  - ***MLH1* (3p22.2, OMIM #120436):** Accounts for ~35–40% of Lynch syndrome; **highest colorectal cancer risk (~46–61% lifetime)**, endometrial (~34–54%), ovarian (~4–20%), gastric, and hepatobiliary/pancreatic cancers.
  - ***PMS2* (7p22.1, OMIM #600259):** **Lowest penetrance** among Lynch genes! Lifetime CRC risk is only **~8–20%** (onset often >50 yr!), endometrial **~13–26%**, and **ovarian cancer risk is NOT significantly elevated above population baseline (~1–3%)**!
- **Associated Genes / Markers / Algorithms:** **Major Technical Trap of *PMS2*:** Exons 11–15 of *PMS2* share >98% sequence identity with the adjacent pseudogene ***PMS2CL*** (and undergo active gene conversion)! Standard short-read NGS without **long-range PCR (LR-PCR) + MLPA or Long-Read Sequencing** misses pathogenic variants and exon deletions in exons 12–15 of *PMS2*!
- **Key Clinical or Technical Pearls:** Because ***PMS2* carries NO elevated ovarian cancer risk**, NCCN 2024–2025 explicitly notes that **routine risk-reducing oophorectomy is NOT recommended solely for *PMS2*** (unlike *MLH1/MSH2/MSH6*!), avoiding unnecessary surgical menopause!

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Loss of MLH1+PMS2 (unmethylated) or isolated PMS2 loss on IHC, or multigene hereditary cancer panel.
- **Workflow / Result Interpretation:** Colonoscopy starts at **age 20–25 every 1–2 years for *MLH1*** vs. **age 30–35 every 1–3 years for *PMS2***! Always verify the testing lab used validated *PMS2*-specific long-range PCR / exon CNV coverage.

## 4.6. MSH2 and MSH6 Genes

### 1. Core Concepts
- **Mechanism / Principle:**
  - ***MSH2* (2p21, OMIM #609309) & *EPCAM*:** Accounts for ~35–40% of Lynch syndrome; **highest overall extracolonic cancer burden**: CRC (~33–52%), endometrial (~21–57%), **ovarian (~8–38% — highest among all Lynch genes!)**, **urothelial tract (renal pelvis/ureter/bladder ~2–20%)**, sebaceous neoplasms (Muir-Torre), prostate, and brain tumors. Note: a recurrent **10 Mb inversion of exons 1–7 of *MSH2* (Boland inversion)** is missed by standard short-read WES unless specifically targeted!
  - ***MSH6* (2p16.3, OMIM #600678):** Intermediate/later-onset CRC risk (~10–44%, mean age >50 yr), **very high endometrial cancer risk (~16–49%!)**, moderate ovarian (~1–13%).
- **Associated Genes / Markers / Algorithms:** *EPCAM* 3'-end deletions (upstream of *MSH2*) confer high CRC risk (~75%) via *MSH2* promoter methylation, with lower endometrial risk unless the deletion extends close to *MSH2*.
- **Key Clinical or Technical Pearls:** **Risk-reducing hysterectomy** (upon completion of childbearing) is discussed for all Lynch genes, while **oophorectomy** is considered primarily for ***MLH1*, *MSH2*, and *MSH6*** (especially *MSH2* given its high ovarian risk!).

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Loss of MSH2+MSH6 or isolated MSH6 on IHC, Muir-Torre sebaceous tumors, urothelial cancer of the upper tract, or family history of CRC/endometrial cancer.
- **Workflow / Result Interpretation:** Colonoscopy starts at **age 20–25 every 1–2 years for *MSH2/EPCAM*** vs. **age 30–35 every 1–3 years for *MSH6***; add **upper-tract urothelial surveillance** (urinalysis starting age 30–35) primarily for *MSH2* carriers (especially with family history).

## 4.7. Lynch-Like Syndrome

### 1. Core Concepts
- **Mechanism / Principle:** **Lynch-Like Syndrome (LLS)** describes patients whose tumors exhibit **dMMR (IHC loss) and/or MSI-H**, *MLH1* promoter methylation/*BRAF* V600E are **absent**, **YET comprehensive germline MMR sequencing + CNV testing is NEGATIVE**! LLS accounts for up to **~50–70% of unexplained dMMR tumors**!
- **Associated Genes / Markers / Algorithms:** Molecular resolution by **paired tumor + germline NGS** reveals that **~60–70% of LLS cases are actually SPORADIC**, caused by **biallelic somatic mutations** (two somatic hits, or 1 somatic mutation + somatic LOH) in *MLH1* or *MSH2*! The remaining ~30% represent: (1) **occult germline MMR mutations** missed by standard testing (e.g., *MSH2* exons 1–7 Boland inversion, deep intronic splicing variants, *PMS2* pseudogene variants, or germline mosaicism); or (2) **germline *MUTYH*, *POLE*, or *POLD1* proofreading polymerase variants** causing secondary somatic MMR mutations!
- **Key Clinical or Technical Pearls:** **Paired tumor MMR sequencing** is now the NCCN-recommended game-changer for LLS! Proving **two somatic MMR hits** in the tumor reclassifies the patient as **sporadic**, sparing their healthy children and siblings from lifelong aggressive every-1–2-year Lynch colonoscopies! Conversely, if tumor sequencing fails to find biallelic somatic hits, manage the patient and first-degree relatives cautiously with heightened colonoscopy surveillance (every 2–3 years) and consider WGS/RNA-seq!

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Every patient with unexplained dMMR/MSI-H tumor (unmethylated, *BRAF* WT) and negative germline Lynch panel.
- **Workflow / Result Interpretation:** Perform **paired somatic tumor NGS** (checking MMR genes + *POLE/POLD1* + LOH) $\rightarrow$ if biallelic somatic MMR hits confirmed, de-escalate family surveillance to average/family-history risk; if unresolved, search for cryptic germline SVs (Boland inversion, RNA-seq) and maintain intermediate-to-high-risk family surveillance.

| Lynch Gene | Lifetime CRC Risk | Lifetime Endometrial Risk | Lifetime Ovarian Risk | Colonoscopy Start & Interval (NCCN 2024–2025) | Unique Clinical & Technical Pearl |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ***MLH1*** | **~46–61%** | ~34–54% | ~4–20% | **Age 20–25**, every **1–2 years** | Must exclude **sporadic *MLH1* hypermethylation / *BRAF* V600E** on tumor IHC loss! |
| ***MSH2 / EPCAM*** | **~33–52%** | ~21–57% | **~8–38%** | **Age 20–25**, every **1–2 years** | Highest extracolonic risk (**urothelial, Muir-Torre, ovarian**); check **Boland exons 1–7 inversion** |
| ***MSH6*** | ~10–44% (later onset) | **~16–49%** | ~1–13% | **Age 30–35**, every **1–3 years** | High endometrial risk; neoadjuvant chemoradiation causes false MSH6 IHC loss! |
| ***PMS2*** | ~8–20% (later onset) | ~13–26% | **Baseline (~1–3%)** | **Age 30–35**, every **1–3 years** | **NO routine oophorectomy** needed; beware ***PMS2CL* pseudogene** (exons 11–15)! |

```mermaid
flowchart TD
    A["Newly Diagnosed Colorectal or Endometrial Cancer (Universal Screening)"] --> B["4-Protein MMR IHC (MLH1, PMS2, MSH2, MSH6) +/- MSI"]
    B --> C{"IHC / MSI Result?"}
    C -- "Intact IHC & MSS" --> D["Low Lynch Risk (Germline Test Only if Age <50 or PREMM5 >=2.5%)"]
    C -- "Loss of MLH1 + PMS2" --> E["CRC: BRAF V600E & MLH1 Methylation | Endometrial: Direct MLH1 Methylation"]
    E --> F{"BRAF V600E (+) or MLH1 Hypermethylated?"}
    F -- "Yes" --> G["Sporadic dMMR (Check Constitutional Epimutation Only if Very Young <50)"]
    F -- "No" --> H["Germline Multigene Lynch Panel (+ CNV / PMS2 LR-PCR / MSH2 Inversion)"]
    C -- "Loss of MSH2+MSH6, Isolated MSH6, or Isolated PMS2" --> H
    H --> I{"Germline Pathogenic Variant Found?"}
    I -- "Yes" --> J["Confirmed Lynch Syndrome -> Gene-Specific NCCN Surveillance + Aspirin + Cascade Testing"]
    I -- "No (Lynch-Like Syndrome)" --> K["Paired Somatic Tumor NGS (MMR + LOH + POLE/POLD1)"]
    K --> L{"Biallelic Somatic MMR Hits Confirmed?"}
    L -- "Yes" --> M["Sporadic Etiology -> De-escalate Family Surveillance"]
    L -- "No" --> N["True Unexplained LLS -> Cryptic SV/RNA-seq & Heightened Family Colonoscopy"]
```

!!! tip "Clinical Pearl — Never Order *BRAF* V600E to Triage MLH1-Deficient Endometrial Cancer!"
    *BRAF* V600E mutations are common in sporadic MLH1-hypermethylated **colorectal cancer**, but are **essentially absent in endometrial cancer**! For MLH1/PMS2 loss in **endometrial cancer**, bypass *BRAF* and go **directly to *MLH1* promoter methylation testing**.

### 3. Case Study & Clinical Reasoning
> **Clinical Vignette:** A 54-year-old man undergoes right hemicolectomy for a Stage III mucinous ascending colon adenocarcinoma. Universal tumor IHC shows **loss of MSH2 and MSH6** (with intact MLH1 and PMS2), and MSI testing is **MSI-H**. Comprehensive germline multigene panel testing (including *MSH2*, *MSH6*, *EPCAM*, *MLH1*, *PMS2*, and *POLE/POLD1*) returns **completely negative**.
>
> **Diagnostic & Management Reasoning:** This patient meets the exact definition of **Lynch-Like Syndrome (LLS)** (unexplained dMMR/MSI-H with negative germline testing). Before committing his three young children to intensive lifelong every-1–2-year Lynch colonoscopies, the clinician orders **paired somatic tumor NGS** of the resected colon cancer. Tumor sequencing detects **two distinct somatic loss-of-function mutations in *MSH2*** (`c.942+3A>T` at 34% VAF and `p.Arg389*` at 31% VAF—both absent in blood). Confirming **biallelic somatic *MSH2* inactivation** resolves the case as **sporadic dMMR CRC**: the patient still benefits from **PD-1 checkpoint inhibitor immunotherapy** if metastatic, while his children are spared unnecessary Lynch syndrome surveillance and instead follow standard family-history CRC screening (colonoscopy starting at age 40–44)!
>
> **Case Study Evidence & Citations:** *Illustrative teaching case modeled on landmark paired tumor–germline sequencing cohorts resolving Lynch-Like Syndrome via biallelic somatic MMR mutations.* Supporting evidence: Mensenkamp AR et al., Somatic mutations in *MLH1* and *MSH2* are a frequent cause of mismatch-repair deficiency in Lynch syndrome-like tumors (*Gastroenterology* 2014; [PMID: 24333619](https://pubmed.ncbi.nlm.nih.gov/24333619/)); Dominguez-Valentin M et al., Prospective Lynch Syndrome Database (PLSD) (*Fam Cancer* 2021; [PMID: 32514930](https://pubmed.ncbi.nlm.nih.gov/32514930/)); Idos G, Valle L, *GeneReviews*: Lynch Syndrome ([NBK1211](https://www.ncbi.nlm.nih.gov/books/NBK1211/)).

---

## Self-Assessment & Quick Review

??? question "Question 1: Why does loss of *MLH1* protein on tumor immunohistochemistry simultaneously cause loss of PMS2 staining, whereas loss of *PMS2* leaves MLH1 staining intact?"
    **Answer:** MLH1 and PMS2 form the obligate MutL$\alpha$ heterodimer, in which **MLH1 is the stabilizing primary subunit**. Without MLH1, free PMS2 is unstable and rapidly degraded (dual loss of MLH1 + PMS2). Conversely, when PMS2 is lost, MLH1 remains stable by pairing with alternative partners (MLH3 or PMS1), resulting in **isolated PMS2 loss** on IHC (exact same principle applies to MSH2 stabilizing MSH6!).

??? question "Question 2: A 42-year-old woman tests positive for a germline pathogenic variant in *PMS2* following cascade testing. How do her NCCN colonoscopy and gynecologic surgical recommendations differ from those of a *MSH2* carrier?"
    **Answer:** ***PMS2*** has much lower penetrance: (1) **Colonoscopy** starts later (**age 30–35 every 1–3 years** vs. age 20–25 every 1–2 years for *MSH2*); (2) **Ovarian cancer risk is NOT significantly elevated** in *PMS2*, so **prophylactic bilateral oophorectomy is NOT routinely recommended** (only hysterectomy may be discussed for endometrial risk after childbearing, whereas *MSH2* carriers carry up to 38% ovarian risk and are advised to consider both hysterectomy and RRBSO!).


---

## References & Further Reading

1. Mensenkamp AR, Vogelaar IP, van Zelst-Stams WA, et al. Somatic mutations in *MLH1* and *MSH2* are a frequent cause of mismatch-repair deficiency in Lynch syndrome-like tumors. *Gastroenterology*. 2014;146(3):643–646.e8. [PMID: 24333619](https://pubmed.ncbi.nlm.nih.gov/24333619/)
2. Dominguez-Valentin M, Sampson JR, Seppälä TT, et al. Cancer risks by gene, age, and gender in 6350 carriers of pathogenic mismatch repair variants: findings from the Prospective Lynch Syndrome Database (PLSD). *Fam Cancer*. 2021;20(1):1–12. [PMID: 32514930](https://pubmed.ncbi.nlm.nih.gov/32514930/)
3. Idos G, Valle L. Lynch Syndrome. *GeneReviews*. [NBK1211](https://www.ncbi.nlm.nih.gov/books/NBK1211/)
4. National Comprehensive Cancer Network (NCCN). Clinical Practice Guidelines in Oncology: Genetic/Familial High-Risk Assessment — Colorectal, Endometrial, Esophageal, and Gastric (v2024–2025): [nccn.org](https://www.nccn.org/)
5. OMIM Entries #120435 (Lynch Syndrome), #120436 (*MLH1*), #609309 (*MSH2*), #600678 (*MSH6*), #600259 (*PMS2*): [omim.org/entry/120435](https://omim.org/entry/120435)
