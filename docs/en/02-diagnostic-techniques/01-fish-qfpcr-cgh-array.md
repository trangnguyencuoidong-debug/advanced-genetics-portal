# 2.1–2.3 FISH, QF-PCR & CGH Array

!!! abstract "Study Status"
    - **Status:** [ ] Not Started | [ ] In Progress | [ ] Completed
    - **Primary References:** Mikhail FM et al. ACMG Technical Laboratory Standards for Constitutional Cytogenomic Microarray Analysis (*Genet Med* 2021); Riggs ER et al. ACMG/ClinGen Technical Standards for CNV Interpretation (*Genet Med* 2020); Miller DT et al. Consensus Statement on Chromosomal Microarray First-Tier Testing (*AJHG* 2010); Mann K, Ogilvie CM. QF-PCR Prenatal Aneuploidy Guidelines (*Prenat Diagn* 2012/2020).

## 2.1. Fluorescence In Situ Hybridization (FISH)

### 1. Core Concepts
- **Mechanism / Principle:** **FISH** hybridizes fluorescently labeled single-stranded DNA probes (typically 50–200 kb) directly to denatured target DNA on fixed metaphase chromosomes or interphase nuclei, visualized via fluorescence microscopy. It bridges classical cytogenetics (~5–10 Mb) and molecular genomics (~100 kb resolution).
  - **Probe classes:** (1) **Centromeric / Chromosome Enumeration Probes (CEP)** targeting $\alpha$-satellite repeats for rapid interphase aneuploidy counting (X, Y, 13, 18, 21); (2) **Locus-Specific Identifier (LSI) probes** for microdeletions (22q11.2, 7q11.23), gene amplifications (*ERBB2/HER2* in breast cancer), or oncogenic fusions (*BCR::ABL1* dual-fusion, *ALK*/*MYC*/*MLL* break-apart probes); and (3) **Subtelomeric & Whole-Chromosome Paint (WCP)** probes for cryptic rearrangements and marker chromosomes.
- **Associated Genes / Markers / Algorithms:** Constitutional targets: *TBX1/HIRA* (22q11.2 DiGeorge), *ELN* (7q11.23 Williams), *SNRPN* (15q11.2 PWS/AS), *SRY* (Yp11.3). Somatic oncology targets: *BCR::ABL1* `t(9;22)`, *PML::RARA* `t(15;17)`, *HER2/CEP17* ratio, 1p/19q codeletion in oligodendroglioma.
- **Key Clinical or Technical Pearls:** **Metaphase FISH** confirms chromosomal location (detecting balanced translocations and insertional translocations in parents!), whereas **interphase FISH** requires no cell culture (24–48 h turnaround) and detects low-level mosaicism across hundreds of cells, but cannot distinguish free trisomy from a Robertsonian translocation.

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Rapid confirmatory testing for classic microdeletions or suspected sex-chromosome/marker origin (*SRY*); parental follow-up to exclude a balanced insertional translocation when a child has a pathogenic microdeletion/duplication; hematologic malignancy fusion/rearrangement testing and *HER2* amplification in FFPE tumor biopsies.
- **Workflow / Result Interpretation:** Always pair a target probe with an internal control probe on the same chromosome; remember that FISH is strictly **hypothesis-driven** ("you only see what you probe for")—so CMA has replaced FISH for broad constitutional screening.

## 2.2. Quantitative Fluorescent Polymerase Chain Reaction (QF-PCR)

### 1. Core Concepts
- **Mechanism / Principle:** **QF-PCR** multiplex-amplifies highly polymorphic autosomal and sex-chromosome **Short Tandem Repeat (STR)** microsatellites (typically 4–6 markers per chromosome 13, 18, 21, X, and Y, plus *AMELX/AMELY* and *SRY*) using fluorescently labeled primers, followed by capillary electrophoresis quantification of peak height/area ratios.
  - **Normal disomic heterozygote:** Two allelic peaks in a **1:1 ratio** (acceptable range 0.8–1.4).
  - **Trisomy:** Either **three equal peaks (1:1:1, triallelic)** or **two peaks in a 2:1 / 1:2 ratio (diallelic)** across $\ge 2$ informative markers on the same chromosome.
  - **Triploidy (`69,XXX` / `69,XXY`):** Triallelic or 2:1 ratios across **all** tested chromosomes simultaneously (a critical advantage over non-SNP CMA!).
- **Associated Genes / Markers / Algorithms:** Chromosomes 13, 18, 21, X, Y STR panels + *AMXY* (amelogenin X/Y sex determination) + *TAF9L* (chromosome 3 vs. X dosage ratio for Turner syndrome `45,X` vs. normal homozygosity).
- **Key Clinical or Technical Pearls:** **Maternal Cell Contamination (MCC)** in amniotic fluid or CVS samples is readily detected by QF-PCR when extra low-level maternal STR peaks appear alongside fetal peaks—preventing catastrophic false-negative or misattributed prenatal diagnoses! Turnaround time is **24–48 hours** at a fraction of the cost of FISH.

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Rapid prenatal aneuploidy diagnosis on uncultured CVS or amniotic fluid (for chromosomes 13, 18, 21, X, Y and triploidy), MCC exclusion prior to prenatal CMA/WES, and rapid investigation of products of conception (POC).
- **Workflow / Result Interpretation:** Because QF-PCR only interrogates targeted STR markers on 5 chromosomes, it **cannot detect structural rearrangements, Robertsonian translocations, balanced translocations, or microdeletions outside targeted loci**—therefore it must be paired with **CMA** (if ultrasound anomalies exist) or **G-banded karyotype** (if trisomy 21/13 is confirmed, to rule out Robertsonian translocation!).

## 2.3. Comparative Genomic Hybridization (CGH Array)

### 1. Core Concepts
- **Mechanism / Principle:** **Array CGH (aCGH)** co-hybridizes differentially fluorescently labeled patient DNA (e.g., Cy3 green) and sex-matched reference DNA (e.g., Cy5 red) onto glass slides spotted with tens of thousands to >1 million oligonucleotide probes spanning the genome. The fluorescence intensity ratio is plotted as $\log_2(\text{Patient}/\text{Reference})$:
  - **Normal diploid (`2 copies`):** $\log_2(2/2) = 0$.
  - **Heterozygous deletion (`1 copy`):** $\log_2(1/2) = -1.0$ (observed ~$-0.5\text{ to }-1.0$).
  - **Heterozygous duplication (`3 copies`):** $\log_2(3/2) = +0.58$ (observed ~$+0.4\text{ to }+0.58$).
  - **Homozygous deletion (`0 copies`):** $\log_2 \ll -2.0$.
  Modern **SNP-array / hybrid oligo+SNP Chromosomal Microarrays (CMA)** add **B-allele frequency (BAF)** tracks (`0, 0.5, 1.0` for diploid; `0, 0.33, 0.67, 1.0` for trisomy/triploidy), enabling detection of **triploidy**, **low-level mosaicism (down to ~5–10%)**, and **copy-neutral Regions of Homozygosity (ROH)** indicating consanguinity or **uniparental isodisomy (UPD)**!
- **Associated Genes / Markers / Algorithms:** ClinGen Dosage Sensitivity Map, DECIPHER, DGV (Database of Genomic Variants), and the **2020 ACMG/ClinGen quantitative CNV scoring framework** ($\ge +0.99$ Pathogenic; $+0.90\text{ to }+0.98$ Likely Pathogenic; $-0.89\text{ to }+0.89$ VUS; $-0.98\text{ to }-0.90$ Likely Benign; $\le -0.99$ Benign).
- **Key Clinical or Technical Pearls:** **Key blind spots of pure oligo-aCGH**: (1) **Balanced rearrangements** (reciprocal/Robertsonian translocations, inversions); (2) **Triploidy** (global copy-number normalization masks uniform 3n gain—only SNP-array detects triploidy!); (3) **Copy-neutral ROH/UPD** (requires SNP probes); (4) **Single-nucleotide variants (SNVs)** and very small exon-level indels below probe resolution (~20–50 kb genome-wide, higher in targeted exons).

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** **First-tier constitutional test** (diagnostic yield ~15–20% vs. ~3–5% for karyotype) for unexplained developmental delay, intellectual disability, autism spectrum disorder, multiple congenital anomalies, and prenatal structural fetal anomalies.
- **Workflow / Result Interpretation:** Whenever CMA detects a terminal deletion paired with a terminal duplication on another chromosome, suspect an **unbalanced translocation** and perform parental G-banded karyotyping; whenever CMA (SNP-array) reveals a single whole-chromosome ROH on an imprinted chromosome (6, 7, 11, 14, 15, 20), test immediately for **uniparental disomy / imprinting disorder**!

| Diagnostic Technique | Effective Resolution | Detects Balanced Rearrangements? | Detects Triploidy? | Detects ROH / Isodisomy? | Primary Clinical Niche |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **G-Banded Karyotype** | ~5–10 Mb | **Yes** | **Yes** | No | Classic aneuploidy, Robertsonian/reciprocal translocations, recurrent miscarriage |
| **FISH** | ~50–200 kb (targeted) | **Yes** (metaphase / break-apart) | **Yes** (interphase CEP) | No | Targeted microdeletions, parental translocation check, cancer fusions/*HER2* |
| **QF-PCR** | STR loci on 13, 18, 21, X, Y | No | **Yes** | Partial (targeted STRs) | Rapid 24–48 h prenatal aneuploidy screen & Maternal Cell Contamination (MCC) check |
| **Oligo-aCGH** | ~20–200 kb genome-wide | **No** | **No** | **No** | Whole-genome CNV detection (deletions/duplications) |
| **SNP / Hybrid CMA** | ~20–200 kb + SNP BAF | **No** | **Yes** | **Yes** | **First-tier** DD/ID/ASD, congenital anomalies, prenatal anomalies, mosaicism (~5–10%) |

```mermaid
flowchart TD
    A["Cytogenomic Diagnostic Referral"] --> B{"Clinical Context?"}
    B -- "Prenatal High-Risk NIPT / Ultrasound Anomaly" --> C["QF-PCR (24-48h Aneuploidy + MCC Check)"]
    C --> D{"QF-PCR Result?"}
    D -- "Trisomy 13 or 21" --> E["G-Banded Karyotype (Rule Out Robertsonian Translocation)"]
    D -- "Normal QF-PCR + Fetal Structural Anomaly" --> F["Hybrid SNP/Oligo CMA (Detects CNVs, Triploidy & ROH)"]
    B -- "Postnatal DD / ID / ASD / Congenital Anomalies" --> F
    B -- "Recurrent Miscarriage / Infertility" --> G["G-Banded Karyotype (Balanced Rearrangements)"]
    F --> H{"Pathogenic CNV or Unbalanced Pair Found?"}
    H -- "Yes" --> I["Parental FISH / Karyotype / CMA -> Recurrence Risk"]
    H -- "No (Normal CMA)" --> J["Escalate to Trio-WES / WGS"]
```

!!! tip "Clinical Pearl — Oligo-aCGH Misses Triploidy; SNP-Array Catches It!"
    Because pure oligo-aCGH normalizes median signal intensity across the entire genome, a triploid sample (`69,XXX`) averages out to `log2 ratio = 0` and appears falsely normal. **SNP-array (or QF-PCR)** immediately reveals triploidy via four B-allele frequency bands (`0, 0.33, 0.67, 1.0`).

### 3. Case Study & Clinical Reasoning
> **Clinical Vignette:** A 2-year-old boy presents with developmental delay, supravalvular aortic stenosis, mild hypercalcemia, stellate iris pattern, and an overly friendly ("cocktail-party") personality. First-tier hybrid oligo+SNP CMA reveals a *de novo* 1.55 Mb heterozygous deletion at `7q11.23` (`log2 ratio = -0.92`, BAF losing the `0.5` heterozygous track), encompassing *ELN* and 26 contiguous genes.
>
> **Diagnostic & Management Reasoning:** This confirms **Williams-Beuren syndrome (OMIM #194050)** caused by NAHR between flanking low-copy repeats on 7q11.23. Note that while targeted *ELN* FISH would also have confirmed this classic clinical diagnosis, CMA precisely delineates deletion size/breakpoints (important because rare atypical deletions sparing *GTF2I* alter neurocognitive prognosis) and excludes secondary CNVs. Parental FISH/CMA confirms *de novo* origin (recurrence risk <1%), while cardiology surveillance (supravalvular aortic/pulmonary stenosis, renal artery stenosis, hypertension) and endocrinology management (avoiding excess vitamin D/calcium) are initiated immediately.
>
> **Case Study Evidence & Citations:** *Illustrative teaching case modeled on classic first-tier CMA diagnosis of Williams-Beuren syndrome (`7q11.23` recurrent deletion, [OMIM #194050](https://omim.org/entry/194050)).* Supporting evidence: Miller DT et al., Consensus statement: chromosomal microarray is a first-tier clinical diagnostic test (*Am J Hum Genet* 2010; [PMID: 20466091](https://pubmed.ncbi.nlm.nih.gov/20466091/)); Riggs ER et al., ACMG/ClinGen Technical Standards for Constitutional CNV Interpretation (*Genet Med* 2020; [PMID: 31690835](https://pubmed.ncbi.nlm.nih.gov/31690835/)); *GeneReviews*: Williams Syndrome ([NBK1116](https://www.ncbi.nlm.nih.gov/books/NBK1116/)).

---

## Self-Assessment & Quick Review

??? question "Question 1: On a prenatal SNP chromosomal microarray of an amniotic fluid sample, all autosomes show a normal `log2 ratio = 0`, yet the B-allele frequency (BAF) plot shows four distinct bands (`0.0, 0.33, 0.67, 1.0`) across every chromosome. What is the diagnosis?"
    **Answer:** **Triploidy (`69,XXX` or `69,XXY`).** Every chromosome is present in three copies (`AAA, AAB, ABB, BBB`), producing B-allele ratios of `0/3, 1/3, 2/3, and 3/3`. Global median normalization keeps the `log2` ratio at `0`, which is why oligo-only aCGH would miss this lethal aberration whereas SNP-array and QF-PCR detect it immediately.

??? question "Question 2: A prenatal QF-PCR on amniotic fluid shows three markers on chromosome 21 with peak area ratios of `1:1:1`, while markers on chromosomes 13, 18, and X show `1:1` ratios. What additional test is mandatory before finalizing recurrence-risk counseling?"
    **Answer:** A **G-banded karyotype** (on cultured amniocytes or postnatal blood). QF-PCR proves trisomy 21 (`1:1:1` triallelic pattern), but cannot determine whether the extra chromosome 21 is free (`47,XX,+21`) or attached via an **unbalanced Robertsonian translocation** (`46,XX,rob(14;21),+21`), which would mandate parental karyotyping.


---

## References & Further Reading

1. Miller DT, Adam MP, Aradhya S, et al. Consensus statement: chromosomal microarray is a first-tier clinical diagnostic test for individuals with developmental disabilities or congenital anomalies. *Am J Hum Genet*. 2010;86(5):749–764. [PMID: 20466091](https://pubmed.ncbi.nlm.nih.gov/20466091/)
2. Riggs ER, Andersen EF, Cherry AM, et al. Technical standards for the interpretation and reporting of constitutional copy-number variants: a joint consensus recommendation of the ACMG and ClinGen. *Genet Med*. 2020;22(2):245–257. [PMID: 31690835](https://pubmed.ncbi.nlm.nih.gov/31690835/)
3. McGowan-Jordan J, Hastings RJ, Moore S, eds. *ISCN 2020/2024: An International System for Human Cytogenomic Nomenclature*. Karger; 2020/2024.
4. OMIM Entry #194050 (Williams-Beuren Syndrome, `7q11.23` deletion): [omim.org/entry/194050](https://omim.org/entry/194050)
5. Clinical Genome Resource (ClinGen) Constitutional CNV & Dosage Sensitivity Portal: [clinicalgenome.org](https://clinicalgenome.org/)
