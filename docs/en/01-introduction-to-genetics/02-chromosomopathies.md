# 1.3–1.5 Chromosomopathies & Alterations

!!! abstract "Study Status"
    - **Status:** [ ] Not Started | [ ] In Progress | [ ] Completed
    - **Primary References:** McGowan-Jordan J, Hastings RJ, Moore S. *ISCN 2020/2024: An International System for Human Cytogenomic Nomenclature*; Riggs ER et al. ACMG/ClinGen Technical Standards for Constitutional Copy-Number Variant (CNV) Interpretation (*Genet Med* 2020); Miller DT et al. Chromosomal Microarray First-Tier Consensus (*AJHG* 2010); Nussbaum RL et al. *Thompson & Thompson Genetics in Medicine* (9th ed.).

## 1.3. Chromosomopathies

### 1. Core Concepts
- **Mechanism / Principle:** Chromosomopathies (cytogenomic disorders) arise from numerical or structural aberrations affecting whole chromosomes or large subchromosomal segments, disrupting the stoichiometric dosage of dozens to thousands of genes simultaneously. They occur in ~0.6–0.9% of live births, ~50% of first-trimester spontaneous abortions, and ~6–11% of stillbirths.
- **Associated Genes / Markers / Algorithms:** Reported using **ISCN** (International System for Human Cytogenomic Nomenclature; e.g., `47,XX,+21`, `arr[GRCh38] 22q11.21(18894835_21464119)x1`). Critical dosage-sensitive genes are curated in the **ClinGen Dosage Sensitivity Map** (HI = haploinsufficiency score 0–3; TS = triplosensitivity score 0–3).
- **Key Clinical or Technical Pearls:** **Constitutional mosaicism** (two or more genetically distinct cell lineages derived from a single zygote via post-zygotic mitotic nondisjunction or anaphase lag) frequently attenuates phenotype severity (e.g., mosaic trisomy 21, mosaic Turner syndrome `45,X/46,XX`) and may be tissue-limited (e.g., Pallister-Killian syndrome, tetrasomy 12p `i(12p)`, often missed in peripheral blood lymphocytes and requiring buccal smear or skin fibroblast testing).

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Multiple congenital anomalies, developmental delay/intellectual disability, autism spectrum disorder, short stature/primary amenorrhea, ambiguous genitalia, infertility/azoospermia, or recurrent miscarriage ($\ge 2$ pregnancy losses).
- **Workflow / Result Interpretation:** Select **G-banded karyotype** (resolution ~5–10 Mb) when classic aneuploidy, balanced translocation/inversion, or recurrent miscarriage is suspected; select **Chromosomal Microarray (CMA)** (resolution ~50–200 kb) as first-tier for unexplained developmental delay, autism, or congenital anomalies; classify CNVs with the 5-tier **ACMG/ClinGen quantitative scoring rubric**.

## 1.4. Numerical Alterations

### 1. Core Concepts
- **Mechanism / Principle:** Numerical alterations divide into **polyploidy** (exact multiples of the haploid set $n=23$, e.g., triploidy `69,XXX`/`69,XXY` from dispermy or diploid gamete; tetraploidy `92,XXXX`, almost universally lethal) and **aneuploidy** (gain or loss of individual chromosomes, $2n \pm 1$). Aneuploidy results primarily from **meiotic nondisjunction**—predominantly maternal meiosis I ($\sim 75\text{–}90\%$ of trisomy 21 cases)—whose risk increases steeply with advanced maternal age due to progressive decay of centromeric cohesin complexes during prolonged dictyotene arrest.
- **Associated Genes / Markers / Algorithms:** Viable autosomal trisomies: **Trisomy 21** (Down syndrome, OMIM #190685, *DYRK1A*, *APP*, *DSCR1*), **Trisomy 18** (Edwards syndrome), **Trisomy 13** (Patau syndrome). Sex chromosome aneuploidies (SCAs): **Turner syndrome** (`45,X`, *SHOX* haploinsufficiency), **Klinefelter syndrome** (`47,XXY`), `47,XXX`, and `47,XYY`.
- **Key Clinical or Technical Pearls:** Only **monosomy X (`45,X`)** is viable among full constitutional monosomies because X-inactivation normally silences one X chromosome; yet $>99\%$ of `45,X` conceptions still abort spontaneously due to haploinsufficiency of pseudoautosomal region (**PAR1/PAR2**) escape genes such as *SHOX*. In Klinefelter syndrome (`47,XXY`), testicular failure leads to hypergonadotropic hypogonadism and azoospermia, yet micro-TESE can still retrieve viable sperm in ~40–50% of patients.

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Prenatal high-risk cfDNA/NIPT or abnormal first-trimester ultrasound (increased nuchal translucency $\ge 3.5$ mm, cystic hygroma, holoprosencephaly, AVSD); postnatal dysmorphic neonate; pubertal delay, tall/short stature, or male infertility.
- **Workflow / Result Interpretation:** Always perform a **karyotype** even when Trisomy 21 or Trisomy 13 is clinically obvious or confirmed by QF-PCR/FISH, because **3–4% of Down syndrome** and **~20% of Patau syndrome** result from an **unbalanced Robertsonian translocation**, which drastically alters parental recurrence risk!

| Numerical Alteration | Classic Karyotype | Live-Birth Incidence | Primary Mechanism | Key Clinical Features & Recurrence Risk |
| :--- | :--- | :--- | :--- | :--- |
| **Down Syndrome (T21)** | `47,XX,+21` (95%); Robertsonian `rob(14;21)` (3–4%); Mosaic (1–2%) | ~1 : 700–800 | Maternal MI nondisjunction (~90%) | Upslanting palpebral fissures, hypotonia, AVSD (40–50%), duodenal atresia, ALL/AML risk; recurrence ~1% (or age-adjusted) for free T21, up to **100%** for `rob(21;21)` carrier |
| **Edwards Syndrome (T18)** | `47,XX,+18` | ~1 : 5,000–6,000 | Maternal MII/MI nondisjunction | Clenched hands with overlapping digits, rocker-bottom feet, VSD/polyvalvular dysplasia, severe IUGR; median survival <2 weeks (5–10% survive >1 yr) |
| **Patau Syndrome (T13)** | `47,XY,+13` (80%); `rob(13;14)` (~20%) | ~1 : 10,000–16,000 | Maternal MI nondisjunction / Robertsonian | Midline defects: holoprosencephaly, cleft lip/palate, postaxial polydactyly, cutis aplasia, microphthalmia |
| **Turner Syndrome** | `45,X` (~45%); Mosaic/isochromosome `i(Xq)` (~55%) | ~1 : 2,500 females | Paternal sex-chromosome loss (~75–80%) | Short stature (*SHOX*), webbed neck, coarctation of aorta/bicuspid aortic valve, horseshoe kidney, streak gonads; **screen for hidden Y material (`SRY`)** (gonadoblastoma risk) |
| **Klinefelter Syndrome** | `47,XXY` | ~1 : 600–650 males | ~50% maternal / ~50% paternal nondisjunction | Tall eunuchoid habitus, small firm testes, gynecomastia, hypergonadotropic hypogonadism, mild language/executive dysfunction |

## 1.5. Structural Alterations

### 1. Core Concepts
- **Mechanism / Principle:** Structural chromosomal rearrangements arise from DNA double-strand breaks (repaired via non-homologous end joining [NHEJ]) or **non-allelic homologous recombination (NAHR)** between low-copy repeats (LCRs / segmental duplications). They are classified as **balanced** (no net gain/loss of genetic material: reciprocal translocations, Robertsonian translocations, paracentric/pericentric inversions) or **unbalanced** (deletions, duplications, ring chromosomes, isochromosomes, unbalanced translocations, marker chromosomes).
- **Associated Genes / Markers / Algorithms:** Classic NAHR microdeletion/microduplication syndromes: **22q11.2 deletion syndrome** (DiGeorge/VCFS, *TBX1*, OMIM #188400), **7q11.23 deletion** (Williams-Beuren syndrome, *ELN*, OMIM #194050), **15q11–q13 deletion** (Prader-Willi/Angelman), **17p11.2 deletion** (Smith-Magenis, *RAI1*), **4p16.3 deletion** (Wolf-Hirschhorn), and **5p deletion** (Cri-du-chat).
- **Key Clinical or Technical Pearls:**
  - **Robertsonian translocations** involve centric fusion of two acrocentric chromosomes (13, 14, 15, 21, 22), losing only redundant short-arm rRNA satellite genes; balanced carriers have 45 chromosomes and a normal phenotype (`45,XX,rob(14;21)(q10;q10)`), but risk unbalanced gametes via adjacent segregation (~10–15% empiric live-birth T21 risk for maternal `rob(14;21)` carriers vs. ~1–2% for paternal carriers).
  - **Balanced rearrangements** are invisible on CMA; conversely, ~6% of *de novo* apparently balanced translocations disrupt a critical gene or TAD at the breakpoint and cause neurodevelopmental phenotypes (detectable by WGS or optical genome mapping).

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Evaluate parental chromosomes via G-banded karyotype whenever a proband carries an unbalanced translocation, Robertsonian trisomy, or terminal deletion + duplication; offer PGT-SR (preimplantation genetic testing for structural rearrangements) or prenatal CVS/amniocentesis to balanced carrier couples.
- **Workflow / Result Interpretation:** Follow a tiered cytogenomic diagnostic pathway matching clinical presentation to assay resolution and balance sensitivity.

```mermaid
flowchart TD
    A["Clinical Suspicion of Chromosomopathy"] --> B{"Primary Clinical Presentation?"}
    B -- "Classic Aneuploidy / Recurrent Miscarriage / Infertility" --> C["G-Banded Karyotype (5-10 Mb; Detects Balanced Rearrangements)"]
    B -- "DD / ID / ASD / Multiple Congenital Anomalies" --> D["Chromosomal Microarray - CMA (50-200 kb CNVs & ROH)"]
    C --> E{"Robertsonian or Unbalanced Translocation Found?"}
    E -- "Yes" --> F["Parental Karyotyping -> Recurrence Risk & PGT-SR Counseling"]
    E -- "Normal Karyotype but High Suspicion" --> D
    D --> G{"ACMG/ClinGen CNV Classification"}
    G -- "Pathogenic / Likely Pathogenic" --> H["Check Parental Inheritance (FISH / qPCR / CMA) & Surveillance"]
    G -- "Normal CMA" --> I["Proceed to Trio-WES / WGS (Monogenic or Balanced Cryptic SV)"]
```

!!! tip "Clinical Pearl — Never Skip Karyotyping in Confirmed Trisomy 21"
    Rapid prenatal or postnatal QF-PCR/FISH confirms three copies of chromosome 21, but **cannot distinguish free trisomy 21 from a Robertsonian translocation** (`46,XX,+21,rob(14;21)` or `rob(21;21)`). Always obtain a formal G-banded karyotype before quoting a low recurrence risk!

### 3. Case Study & Clinical Reasoning
> **Clinical Vignette:** A healthy 29-year-old couple presents after their newborn daughter is diagnosed with Down syndrome and a complete atrioventricular septal defect (AVSD). Rapid QF-PCR on cord blood confirms trisomy 21, and follow-up G-banded karyotype reports `46,XX,rob(14;21)(q10;q10),+21`.
>
> **Diagnostic & Management Reasoning:** Because the neonate has an **unbalanced Robertsonian translocation**, parental karyotyping is mandatory. Maternal karyotype reveals `45,XX,rob(14;21)(q10;q10)` (a balanced carrier); paternal karyotype is `46,XY`. Unlike free trisomy 21 (recurrence risk ~1% at age 29), a maternal `rob(14;21)` carrier has an **empiric ~10–15% risk of live-born trisomy 21** in each future pregnancy (and elevated risk of miscarriage due to monosomy 21, trisomy 14, and monosomy 14). Crucially, if the balanced translocation had been `rob(21;21)`, the risk of trisomy 21 among viable pregnancies would be **100%**. The couple should be counseled regarding cascade karyotyping for maternal siblings/relatives and offered reproductive options including **PGT-SR** or prenatal diagnostic testing (CVS/amniocentesis).
>
> **Case Study Evidence & Citations:** *Illustrative teaching case modeled on classical cytogenomic counseling for Robertsonian translocation Down syndrome ([OMIM #190685](https://omim.org/entry/190685)).* Supporting evidence: McGowan-Jordan J, Hastings RJ, Moore S, *ISCN 2020/2024: An International System for Human Cytogenomic Nomenclature*; Nussbaum RL et al., *Thompson & Thompson Genetics in Medicine* (9th ed., 2023 — empiric recurrence risks for maternal vs. paternal `rob(14;21)` and `rob(21;21)` carriers); Miller DT et al., Chromosomal microarray first-tier consensus (*Am J Hum Genet* 2010; [PMID: 20466091](https://pubmed.ncbi.nlm.nih.gov/20466091/)).

---

## Self-Assessment & Quick Review

??? question "Question 1: Why does a standard Chromosomal Microarray (CMA) fail to detect a balanced reciprocal translocation in a couple experiencing recurrent pregnancy loss?"
    **Answer:** CMA (array CGH or SNP array) measures relative DNA copy-number dosage across genomic probes. Because a **balanced reciprocal translocation** exchanges chromosomal segments without net gain or loss of DNA, copy-number ratios remain normal (`log2 ratio = 0`). **G-banded karyotyping** (or Optical Genome Mapping / long-read WGS) is required to detect balanced rearrangements.

??? question "Question 2: A 14-year-old girl with short stature and primary amenorrhea has karyotype `45,X[24]/46,X,+mar[6]`. What critical molecular follow-up is mandatory and why?"
    **Answer:** Perform **FISH or PCR for Y-chromosome sequences (specifically *SRY* and centromeric Y/TSPY region)** to determine whether the small supernumerary marker chromosome (`+mar`) originates from the Y chromosome. Presence of Y-derived material (particularly the pericentromeric gonadoblastoma locus *GBY*/*TSPY*) in dysgenetic gonads confers a **10–30% risk of gonadoblastoma**, warranting prophylactic bilateral gonadectomy.


---

## References & Further Reading

1. Riggs ER, Andersen EF, Cherry AM, et al. Technical standards for the interpretation and reporting of constitutional copy-number variants: a joint consensus recommendation of the ACMG and ClinGen. *Genet Med*. 2020;22(2):245–257. [PMID: 31690835](https://pubmed.ncbi.nlm.nih.gov/31690835/)
2. Miller DT, Adam MP, Aradhya S, et al. Consensus statement: chromosomal microarray is a first-tier clinical diagnostic test for individuals with developmental disabilities or congenital anomalies. *Am J Hum Genet*. 2010;86(5):749–764. [PMID: 20466091](https://pubmed.ncbi.nlm.nih.gov/20466091/)
3. McGowan-Jordan J, Hastings RJ, Moore S, eds. *ISCN 2020/2024: An International System for Human Cytogenomic Nomenclature*. Karger; 2020/2024.
4. OMIM Entry #190685 (Down Syndrome), #188400 (DiGeorge / 22q11.2 Deletion Syndrome), #194050 (Williams-Beuren Syndrome): [omim.org/entry/190685](https://omim.org/entry/190685)
5. ClinGen Dosage Sensitivity Map (Haploinsufficiency & Triplosensitivity Curations): [clinicalgenome.org](https://clinicalgenome.org/)
