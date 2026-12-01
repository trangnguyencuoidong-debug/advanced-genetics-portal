# 6.6–6.10 Adrenal, Phosphocalcium, Lipids & Endocrine Tumors

!!! abstract "Study Status"
    - **Status:** [ ] Not Started | [ ] In Progress | [ ] Completed
    - **Primary References:** Speiser PW et al. **Endocrine Society Clinical Practice Guideline: Congenital Adrenal Hyperplasia due to 21-Hydroxylase Deficiency** (*J Clin Endocrinol Metab* 2018); Lenders JWM et al. **Endocrine Society Pheochromocytoma & Paraganglioma Guideline** (*JCEM* 2014) & Toledo RA et al. Consensus on *SDHx*/PPGL Genetics (*Nat Rev Endocrinol* 2017/2023); Wells SA et al. **ATA Revised Medullary Thyroid Carcinoma Guidelines** (*Thyroid* 2015); Haffner D et al. XLH / Burosumab Consensus (*Nat Rev Nephrol* 2019/2025).

## 6.6. Congenital Adrenal Hyperplasia

### 1. Core Concepts
- **Mechanism / Principle:** **Congenital Adrenal Hyperplasia (CAH)** is a group of **autosomal recessive** adrenal steroidogenesis enzyme defects causing impaired cortisol synthesis $\rightarrow$ loss of negative feedback $\rightarrow$ elevated ACTH $\rightarrow$ adrenal hyperplasia and accumulation of upstream steroid precursors. **>95% of all CAH** is caused by **21-hydroxylase deficiency (OMIM #201910, ***CYP21A2***, 6p21.33)**, shunting precursors (**17-hydroxyprogesterone, 17-OHP**) into adrenal **androgens** while causing aldosterone/cortisol deficiency!
- **Associated Genes / Markers / Algorithms:**
  - ***CYP21A2* Phenotypic Spectrum (Strong Genotype–Phenotype Correlation—Severity Dictated by the MILDER Allele!):**
    - **Classic Salt-Wasting (SW-CAH, 0% enzyme activity — gene deletions, large conversions, `IVS2-13A/C>G`):** Life-threatening **neonatal hyponatremic hyperkalemic adrenal crisis (days 7–14 of life)** + **46,XX virilized/ambiguous genitalia**!
    - **Classic Simple Virilizing (SV-CAH, ~1–2% activity — `p.Ile173Asn`):** 46,XX virilization & early pseudopuberty without neonatal salt crisis.
    - **Non-Classic CAH (NC-CAH, ~20–50% activity — `p.Val282Leu`, prevalence ~1:200–1:1,000!):** Late-onset hirsutism, acne, oligomenorrhea, infertility mimicking PCOS!
  - **Rarer CAH forms:** ***CYP11B1*** (11$\beta$-hydroxylase deficiency: virilization + **hypertension & hypokalemia** via DOC accumulation!), ***CYP17A1*** (17$\alpha$-hydroxylase: hypertension + **46,XY undervirilization** + primary amenorrhea), ***HSD3B2***, ***STAR*** (lipoid CAH).
- **Key Clinical or Technical Pearls:** **MAJOR TECHNICAL TRAP:** *CYP21A2* lies in the RCCX module directly adjacent to a **98%-identical pseudogene (*CYP21A1P*)**! Standard short-read WES **FAILS** on *CYP21A2*! Diagnosis requires **allele-specific Long-Range PCR + Sanger + MLPA** (or **Long-Read PacBio HiFi/ONT sequencing**) to distinguish true *CYP21A2* variants, chimeric deletions, and duplicated *CYP21A2* alleles!

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Positive newborn screening elevated 17-OHP, 46,XX ambiguous genitalia, neonatal salt-wasting crisis, or hyperandrogenic PCOS-like adult females (stimulated 17-OHP $>10$ ng/mL).
- **Workflow / Result Interpretation:** **Preconception reproductive counseling in NC-CAH is critical:** ~60–70% of NC-CAH women are **compound heterozygotes carrying ONE mild (`p.Val282Leu`) AND ONE severe classic allele** $\rightarrow$ always genotype the **partner** to quantify classic CAH offspring risk!

## 6.7. Genetics of Phosphocalcium Metabolism

### 1. Core Concepts
- **Mechanism / Principle:** Calcium and phosphate homeostasis is tightly governed by the **PTH–Vitamin D–FGF23–CaSR axis** across parathyroid, bone, intestine, and renal tubules.
- **Associated Genes / Markers / Algorithms:**
  - **X-linked Hypophosphatemia (XLH, OMIM #307800 — ***PHEX***, X-linked Dominant):** Most common hereditary rickets (~1:20,000)! *PHEX* loss elevates **FGF23**, causing renal phosphate wasting (low TmP/GFR), suppressed $1,25(\text{OH})_2\text{D}$, bowing legs, short stature, dental abscesses, and adult enthesopathy/pseudofractures. **PRECISION THERAPY:** **Burosumab** (anti-FGF23 monoclonal antibody) directly normalizes serum phosphate and heals rickets!
  - **Familial Hypocalciuric Hypercalcemia (FHH1 — ***CASR*** LoF, AD; FHH2 *GNA11*; FHH3 *AP2S1*):** Benign lifelong mild hypercalcemia with normal/mildly raised PTH and **very low urinary calcium-to-creatinine clearance ratio (UCCR <0.01)**! **CRITICAL SURGICAL TRAP:** Misdiagnosing FHH as primary hyperparathyroidism leads to **unnecessary, failed parathyroidectomy**! (Note: **biallelic *CASR* LoF** causes life-threatening **Neonatal Severe Hyperparathyroidism [NSHPT]**!).
  - **Pseudohypoparathyroidism (PHP1A / Albright Hereditary Osteodystrophy — ***GNAS***, Imprinted Maternal Loss!):** End-organ **PTH resistance** (hypocalcemia, hyperphosphatemia, **HIGH PTH!**) + short stature, obesity, brachydactyly (short 4th/5th metacarpals), subcutaneous ossifications when inherited from the **mother** (vs. **Pseudopseudohypoparathyroidism [PPHP]** with AHO skeletal signs but normal calcium/PTH when inherited from the **father**!).
  - **Vitamin D–Dependent Rickets:** Type 1A (*CYP27B1* — $1\alpha$-hydroxylase deficiency, responds to calcitriol); Type 2A (*VDR* — calcitriol resistance + **alopecia**!).

## 6.8. Familial Hypocholesterolemia

### 1. Core Concepts
- **Mechanism / Principle:** Monogenic **hypocholesterolemia / hypobetalipoproteinemia** encompasses rare Mendelian disorders of **apoB-containing lipoprotein assembly, secretion, or accelerated LDL clearance** (markedly reduced LDL-C and apoB <5th percentile). While several syndromes cause severe malabsorption and neurological degeneration if untreated, loss-of-function variants in ***PCSK9*** and ***ANGPTL3*** confer **dramatic lifelong protection against coronary artery disease**—directly inspiring modern lipid-lowering drugs (alirocumab/evolocumab/inclisiran & evinacumab)!
- **Associated Genes / Markers / Algorithms:**
  - **Abetalipoproteinemia (ABL, OMIM #200100 — ***MTTP***, AR):** Complete absence of microsomal triglyceride transfer protein $\rightarrow$ near-zero apoB, LDL-C, and chylomicrons! Presents in infancy with **fat malabsorption/steatorrhea, failure to thrive, peripheral smear acanthocytosis**, and progressive **fat-soluble vitamin deficiency** (severe **Vitamin E–deficiency spinocerebellar ataxia**, **atypical retinitis pigmentosa** [Vitamin A/E], coagulopathy [Vitamin K])! **LIFE-SAVING THERAPY:** Low-fat diet + **massive-dose oral Vitamin E (100–300 IU/kg/day) + Vitamins A, D, K** halts neurological and retinal degeneration!
  - **Familial Hypobetalipoproteinemia (FHBL1 — ***APOB*** truncating variants, Codominant):** Heterozygotes have low LDL-C (~20–50 mg/dL) and risk of **hepatic steatosis (MASLD/cirrhosis)** due to trapped intrahepatic triglycerides; homozygotes mimic ABL!
  - **Chylomicron Retention Disease (Anderson disease — ***SAR1B***, AR):** Selective chylomicron retention with enterocyte lipid engorgement ("white hoarfrost" duodenal mucosa!).
  - **Familial Combined Hypolipidemia (***ANGPTL3***, AR) & ***PCSK9*** LoF (AD):** Benign cardioprotective low LDL-C (plus low HDL/TG in *ANGPTL3*) without malabsorption or fatty liver!

## 6.9. Paraganglioma and Pheochromocytoma

### 1. Core Concepts
- **Mechanism / Principle:** **Pheochromocytomas and Paragangliomas (PPGLs)** hold the **HIGHEST germline heritability of ANY human solid tumor (~35–40%!)**—mandating **UNIVERSAL germline genetic testing in 100% of PPGL patients** regardless of age or family history! PPGL susceptibility genes divide into three biological clusters:
  - **Cluster 1 (Pseudohypoxia / TCA Cycle — Highest Metastatic Risk!):** ***SDHB*** (highest metastatic risk ~30–50% — extra-adrenal thoracic/abdominal PGL!), ***SDHD*** (**MATERNAL IMPRINTING — disease manifests almost exclusively upon PATERNAL transmission!** Multiple head & neck PGLs!), ***SDHC***, ***SDHA***, ***SDHAF2***, ***VHL***, ***FH*** (HLRCC), *EPAS1/HIF2A* (mosaic Pacak-Zhuang syndrome).
  - **Cluster 2 (Kinase Signaling — Predominantly Adrenal Pheochromocytoma):** ***RET*** (MEN2), ***NF1***, ***TMEM127***, ***MAX*** (also paternal imprinting!).
- **Associated Genes / Markers / Algorithms:** Universal **SDHB immunohistochemistry** on tumor tissue: loss of SDHB staining reliably flags a defect in *any* *SDHx* subunit! **Biochemical profile hints at genotype:** Cluster 1 (*SDHx/VHL*) tumors are typically **noradrenergic/dopaminergic** (normetanephrine / 3-methoxytyramine!), whereas Cluster 2 (*RET/NF1*) are **adrenergic** (metanephrine)!
- **Key Clinical or Technical Pearls:** **Never biopsy a suspected PPGL or operate without $\alpha$-adrenergic blockade first!** Identifying ***SDHB*** mandates lifelong intensive imaging (every 1–2 years whole-body MRI + $^{68}\text{Ga}$-DOTATATE PET/CT!) due to high malignant/metastatic potential, plus screening for associated **GIST** and **SDH-deficient RCC**!

## 6.10. Medullary Thyroid Carcinoma

### 1. Core Concepts
- **Mechanism / Principle:** **Medullary Thyroid Carcinoma (MTC)** arises from parafollicular **calcitonin-secreting C-cells**. Roughly **25% of all MTC is hereditary** (**MEN2A, MEN2B, or Familial MTC**), caused by autosomal dominant **gain-of-function missense variants** in the ***RET*** receptor tyrosine kinase proto-oncogene (10q11.21) causing constitutive dimerization/autophosphorylation!
- **Associated Genes / Markers / Algorithms:** **ATA 2015 Codon-Based Risk Stratification of *RET*** (directly guides prophylactic thyroidectomy timing!):
  - **Highest Risk (HST):** ***RET* `p.Met918Thr`** (**MEN2B**, >95% *de novo*!) $\rightarrow$ **Prophylactic total thyroidectomy within the FIRST YEAR OF LIFE (before age 1)!**
  - **High Risk (H):** ***RET* `p.Cys634Arg/Tyr/Phe/Gly/Ser/Trp`** (classic MEN2A, ~85% of MEN2A!) & `p.Ala883Phe` $\rightarrow$ **Prophylactic total thyroidectomy at or before AGE 5** (or earlier if serum calcitonin rises!).
  - **Moderate Risk (MOD):** Exons 8, 10, 11, 13–15 (`C609, C611, C618, C620, V804M, L790F`, etc.) $\rightarrow$ Annual serum calcitonin + neck US; thyroidectomy when calcitonin elevates or per family preference.
- **Key Clinical or Technical Pearls:** **100% of patients with apparently sporadic MTC MUST undergo germline *RET* testing** (~6–10% harbor occult germline *RET* variants!). For metastatic *RET*-mutant MTC, highly selective **RET tyrosine kinase inhibitors (selpercatinib, pralsetinib)** achieve ~70–80% objective response rates!

| Endocrine / Metabolic Disorder | Core Genes (Inheritance) | Diagnostic Hallmark / Technical Trap | Precision Intervention / Surveillance |
| :--- | :--- | :--- | :--- |
| **CAH (21-Hydroxylase)** | ***CYP21A2*** (AR) | High 17-OHP; **98%-identical pseudogene *CYP21A1P*** (WES fails $\rightarrow$ LR-PCR + MLPA / Long-Read!) | Hydrocortisone + fludrocortisone; test **partner of NC-CAH** (often carries 1 severe allele!) |
| **XLH / FHH / PHP1A** | ***PHEX*** (XLD) / ***CASR*** (AD) / ***GNAS*** (Maternal Imprint) | High FGF23 (*PHEX*); **UCCR <0.01** (*CASR* FHH); High PTH + AHO (*GNAS*) | **Burosumab** (XLH); **AVOID surgery in FHH!** |
| **Hypocholesterolemia** | ***MTTP*** (ABL, AR), ***APOB*** (FHBL), ***PCSK9***, ***ANGPTL3*** | Acanthocytes + ataxia/RP (*MTTP*); hepatic steatosis (*APOB*); cardioprotection (*PCSK9*) | **Massive Vitamin E + A/D/K** prevents blindness/ataxia in ABL (*MTTP*)! |
| **PPGL** | ***SDHB, SDHD, SDHC, SDHA, VHL, RET, NF1, MAX, TMEM127*** | **~40% hereditary!** *SDHD*/*MAX* = **paternal transmission**; SDHB IHC loss | **Universal germline testing**; lifelong whole-body MRI/DOTATATE in ***SDHB***! |
| **Medullary Thyroid Cancer** | ***RET*** (AD, GoF codons) | Elevated calcitonin/CEA; **~25% hereditary** | **ATA codon-guided thyroidectomy** (<1 yr `M918T`; $\le 5$ yr `C634`); **selpercatinib**; exclude pheo first! |

```mermaid
flowchart TD
    A["Endocrine Tumor / Metabolic Referral"] --> B{"Clinical Presentation?"}
    B -- "PPGL (100% Universal Testing!)" --> C["PPGL Panel (SDHB/D/C/A, VHL, RET, NF1, MAX, TMEM127, FH) + Tumor SDHB IHC"]
    C --> D["SDHB: Intensive Metastatic Surveillance | SDHD/MAX: Paternal Imprinting Counseling"]
    B -- "Medullary Thyroid Cancer (100% Universal RET Testing!)" --> E["Germline RET Exon/Codon Analysis + Exclude Pheochromocytoma First!"]
    E --> F["ATA Risk: M918T (<1 yr) | C634 (<=5 yr) | Moderate (Calcitonin-Guided) | Selpercatinib if Metastatic"]
    B -- "Elevated 17-OHP / Virilization (CAH)" --> G["CYP21A2 Long-Range PCR + MLPA or Long-Read Sequencing (Avoid CYP21A1P Pseudogene Trap!)"]
    B -- "Asymptomatic Mild Hypercalcemia + UCCR <0.01" --> H["CASR / GNA11 / AP2S1 Testing -> Confirm FHH & AVOID Parathyroidectomy!"]
```

!!! tip "Clinical Pearl — *SDHD* Exhibits Paternal-Only Transmission (Maternal Imprinting)!"
    Although ***SDHD*** is located on chromosome 11q23 (autosomal), paragangliomas almost exclusively develop when the variant is inherited from the **FATHER**! A child inheriting *SDHD* from their **mother** almost never develops tumors (risk <1%), yet a son who inherits it from his mother will still pass a **50% active tumor risk** to his own children!

### 3. Case Study & Clinical Reasoning
> **Clinical Vignette:** A 34-year-old woman presents with paroxysmal headaches, palpitations, and hypertension (190/110 mmHg). Plasma free normetanephrine is 8× the upper limit of normal, and abdominal MRI identifies a 4.5 cm retroperitoneal extra-adrenal paraganglioma adjacent to the organ of Zuckerkandl. After 14 days of $\alpha$-adrenergic blockade (doxazosin), the tumor is resected; pathology shows complete loss of **SDHB** staining on IHC. Universal germline PPGL panel testing confirms a heterozygous pathogenic variant in ***SDHB*** (`c.725G>A`, `p.Arg242His`).
>
> **Diagnostic & Management Reasoning:** Every PPGL patient qualifies for germline genetic testing regardless of family history. Confirming ***SDHB*** carries profound lifelong clinical consequences: (1) *SDHB* confers the **highest malignant/metastatic potential (~30–50%)** of any PPGL gene, requiring lifelong annual plasma/urine metanephrines + **whole-body MRI every 1–2 years** (and $^{68}\text{Ga}$-DOTATATE PET/CT for staging); (2) screen for *SDHB*-associated **renal cell carcinoma** and **wild-type GIST**; and (3) offer **cascade *SDHB* testing** to all first-degree relatives starting in **childhood (ages 6–10)** because pediatric *SDHB* tumors can metastasize early!
>
> **Case Study Evidence & Citations:** *Illustrative endocrine-oncology vignette modeled on universal germline PPGL testing and high-metastatic-risk *SDHB* paraganglioma management ([OMIM #115310](https://omim.org/entry/115310)).* Supporting evidence: Lenders JWM et al., Pheochromocytoma and Paraganglioma: An Endocrine Society Clinical Practice Guideline (*J Clin Endocrinol Metab* 2014; [PMID: 24893135](https://pubmed.ncbi.nlm.nih.gov/24893135/)); *GeneReviews*: Hereditary Paraganglioma-Pheochromocytoma Syndromes ([NBK1116](https://www.ncbi.nlm.nih.gov/books/NBK1116/)).

---

## Self-Assessment & Quick Review

??? question "Question 1: A 42-year-old asymptomatic man has persistent mild hypercalcemia (10.9 mg/dL), borderline-high PTH (72 pg/mL), and a 24-hour urinary calcium-to-creatinine clearance ratio (UCCR) of 0.004. Why must *CASR* genetic testing precede any referral for parathyroid surgery?"
    **Answer:** A **UCCR <0.01** with mild lifelong hypercalcemia strongly indicates **Familial Hypocalciuric Hypercalcemia Type 1 (FHH1, heterozygous *CASR* loss-of-function)**. FHH1 is a completely benign condition requiring **NO treatment**; parathyroidectomy fails to normalize calcium (persistent hypercalcemia due to global set-point shift) and exposes the patient to unnecessary surgical complications!

??? question "Question 2: A 9-month-old infant with failure to thrive, steatorrhea, plasma LDL-C <5 mg/dL, undetectable apoB, and spiculated acanthocytes on peripheral blood smear is diagnosed with Abetalipoproteinemia (*MTTP*). What single vitamin deficiency causes the most devastating irreversible spinocerebellar ataxia and retinal degeneration, and how is it treated?"
    **Answer:** **Severe Vitamin E (and Vitamin A) deficiency**, because chylomicrons and VLDL/LDL are strictly required to absorb and transport fat-soluble vitamins into circulation and tissues. Immediate initiation of **high-dose oral Vitamin E (100–300 IU/kg/day)** alongside Vitamins A, D, and K plus a low-long-chain-fat diet prevents devastating neurological ataxia and retinitis pigmentosa!


---

## References & Further Reading

1. Speiser PW, Arlt W, Auchus RJ, et al. Congenital adrenal hyperplasia due to steroid 21-hydroxylase deficiency: an Endocrine Society clinical practice guideline. *J Clin Endocrinol Metab*. 2018;103(11):4043–4088. [PMID: 30165655](https://pubmed.ncbi.nlm.nih.gov/30165655/)
2. Lenders JWM, Duh QY, Eisenhofer G, et al. Pheochromocytoma and paraganglioma: an Endocrine Society clinical practice guideline. *J Clin Endocrinol Metab*. 2014;99(6):1915–1942. [PMID: 24893135](https://pubmed.ncbi.nlm.nih.gov/24893135/)
3. Wells SA Jr, Asa SL, Dralle H, et al. Revised American Thyroid Association guidelines for the management of medullary thyroid carcinoma. *Thyroid*. 2015;25(6):567–610. [PMID: 25810047](https://pubmed.ncbi.nlm.nih.gov/25810047/)
4. OMIM Entries #201910 (CAH *CYP21A2*), #307800 (XLH *PHEX*), #200100 (Abetalipoproteinemia *MTTP*), #115310 (PGL4 *SDHB*), #171400 (MEN2A *RET*): [omim.org/entry/115310](https://omim.org/entry/115310)
5. *GeneReviews* Endocrine & Hereditary Tumor Chapters (21-Hydroxylase CAH, XLH, PPGL, MEN2): [NBK1116](https://www.ncbi.nlm.nih.gov/books/NBK1116/)
