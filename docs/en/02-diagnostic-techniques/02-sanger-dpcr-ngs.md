# 2.4–2.5 Sanger Sequencing, Digital PCR & NGS

!!! abstract "Study Status"
    - **Status:** [ ] Not Started | [ ] In Progress | [ ] Completed
    - **Primary References:** Rehm HL et al. ACMG Clinical Laboratory Standards for Next-Generation Sequencing (*Genet Med* 2013/2020); Richards S et al. ACMG/AMP Variant Interpretation Standards (*Genet Med* 2015) & ClinGen SVI Bayesian Point System (Tavtigian et al., 2020; ClinGen SVI 2024–2025 updates); Manickam K et al. ACMG Pediatric Exome/Genome First-Tier Guideline (*Genet Med* 2021); Huggett JF et al. Digital MIQE Guidelines (*Clin Chem* 2020).

## 2.4. Sanger Sequencing

### 1. Core Concepts
- **Mechanism / Principle:** **Sanger (dideoxy chain-termination) sequencing** utilizes DNA polymerase, standard deoxynucleotides (dNTPs), and a small fraction of fluorescently labeled **2',3'-dideoxynucleotides (ddNTPs)** lacking a 3'-OH group. Incorporation of a ddNTP terminates strand elongation at every base position, generating fragments of all possible lengths that are separated by single-base-resolution **capillary electrophoresis** and read as a four-color electropherogram (read lengths ~600–900 bp).
- **Associated Genes / Markers / Algorithms:** Gold-standard orthogonal confirmation for low-quality/indel NGS calls, single-site familial **cascade testing**, targeted gap-filling of GC-rich/homologous exons (*PKD1*, *PMS2*, *STRC* using long-range PCR), and single-gene hotspot assays (*FGFR3* `p.Gly380Arg`).
- **Key Clinical or Technical Pearls:** Limit of detection for somatic or mosaic variants is only **~15–20% variant allele fraction (VAF)**; therefore, Sanger sequencing **misses low-level mosaicism (<15% VAF)** and **cannot detect whole-exon deletions/duplications** (hemizygous wild-type allele looks completely normal!). Also beware **allelic dropout (ADO)** when an unsuspected SNP lies under a PCR primer binding site.

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Predictive familial cascade testing for a known single-nucleotide variant or small indel; orthogonal verification of NGS calls in low-complexity, homologous, or borderline quality-score regions; rapid single-amplicon confirmation of parental segregation (confirming *de novo* or *in trans* status).
- **Workflow / Result Interpretation:** Inspect both forward and reverse strand electropherograms; confirm absence of primer-site common SNPs in gnomAD before reporting a homozygous or negative familial result.

## 2.4.1. Digital PCR

### 1. Core Concepts
- **Mechanism / Principle:** **Digital PCR (dPCR)**—including droplet digital PCR (**ddPCR**, partitioning a reaction into ~20,000 nanoliter water-in-oil droplets) and chip/nanoplate dPCR—partitions a DNA sample so that each micro-reaction contains $0, 1, \text{or } \ge 2$ target molecules. End-point PCR fluorescence counts positive vs. negative partitions and applies **Poisson statistics** ($\lambda = -\ln(1 - p)$, where $p$ is the fraction of positive partitions) to achieve **absolute quantification without standard curves**.
- **Associated Genes / Markers / Algorithms:** Ultra-sensitive mutation detection down to **0.01–0.1% VAF** (*EGFR* T790M / L858R, *KRAS* G12C, *BRAF* V600E, *PIK3CA* mosaicism in PROS/CLOVES overgrowth); precise copy-number quantification (*SMN1/SMN2* exon 7 copy number, *CYP2D6*, *HER2* amplification); *BCR::ABL1* minimal residual disease (MRD) monitoring; non-invasive fetal genotyping from maternal cfDNA (*RHD*, paternal monogenic variants).
- **Key Clinical or Technical Pearls:** Unlike conventional qPCR, dPCR is highly tolerant to PCR inhibitors and directly quantifies rare mutant alleles in **liquid biopsy (ctDNA)** or **low-level tissue mosaicism** (e.g., *PIK3CA* / *AKT1* / *GNAQ* somatic mosaicism in vascular malformations where Sanger and standard WES fail).

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Liquid biopsy monitoring of known actionable oncogenic mutations (*EGFR*, *KRAS*, *ESR1*); detection of ultra-low-level somatic/parental germline mosaicism (0.1–5% VAF); high-precision gene copy-number verification (*SMN1/SMN2*).
- **Workflow / Result Interpretation:** Because dPCR is strictly **targeted** (requiring pre-designed mutation-specific probes), it complements rather than replaces NGS discovery panels; validate false-positive droplet thresholds using wild-type negative controls.

## 2.5. Massive Next-Generation Sequencing (NGS)

### 1. Core Concepts
- **Mechanism / Principle:** **Massively parallel short-read NGS** (predominantly Sequencing-by-Synthesis [SBS], 150-bp paired-end reads) sequences millions to billions of DNA fragments simultaneously across three clinical tiers:
  1. **Targeted Gene Panels:** High read depth (100×–500× germline; 500×–2,000× somatic), highest analytic sensitivity for targeted genes, minimal secondary findings.
  2. **Whole-Exome Sequencing (WES):** Captures ~1.5% of the genome (~20,000 protein-coding genes + canonical splice sites, typical depth 80×–120×); ACMG 2021 recommends **WES/WGS as first- or second-tier testing** for pediatric congenital anomalies and developmental delay/intellectual disability (diagnostic yield ~30–40%, highest with **trio-WES**).
  3. **Whole-Genome Sequencing (WGS):** Uniform coverage (~30×–40×) across coding **and** non-coding regions without PCR capture bias, detecting SNVs, indels, **CNVs, balanced structural variants, deep intronic variants, mitochondrial genomes, and select repeat expansions** in a single test!
  Emerging **Long-Read Sequencing (PacBio HiFi, Oxford Nanopore; 10–100+ kb reads)** resolves dark/camouflaged pseudogene regions (*PKD1*, *CYP21A2*, *SMN1/2*, *PMS2*), directly phases alleles *in cis/trans*, sizes giant tandem repeats (*FMR1*, *RFC1*, *C9orf72*), and reads **native 5mC DNA methylation simultaneously**.
- **Associated Genes / Markers / Algorithms:** Bioinformatics pipeline: `FASTQ` (QC) $\rightarrow$ Alignment (`BWA-MEM2` to GRCh38) $\rightarrow$ `BAM/CRAM` (mark duplicates, BQSR) $\rightarrow$ Variant Calling (`GATK HaplotypeCaller`, `DeepVariant`, `Manta`/`DRAGEN` for SVs, `ExpansionHunter` for STRs) $\rightarrow$ `VCF` $\rightarrow$ Annotation & Prioritization (gnomAD, ClinVar, SpliceAI, REVEL, AlphaMissense, Exomiser/HPO) $\rightarrow$ **ACMG/AMP–ClinGen SVI Bayesian Classification**.
- **Key Clinical or Technical Pearls:** Under the **ClinGen SVI Bayesian Point System** (Tavtigian et al. / 2024–2025 VCEP updates), evidence strengths map to quantitative points: **Supporting = +1**, **Moderate = +2**, **Strong = +4**, **Very Strong = +8** (benign criteria carry negative points: $-1, -4$). Classification thresholds: **Pathogenic $\ge 10$ pts**, **Likely Pathogenic $6\text{–}9$ pts**, **VUS $0\text{–}5$ pts**, **Likely Benign $-1\text{ to }-6$ pts**, **Benign $\le -7$ pts**. Notably, ClinGen SVI downgraded **PM2** (absent in gnomAD) from Moderate (+2) to **Supporting (+1)** and calibrated **PP3/BP4** computational tools (REVEL, BayesDel) up to Strong strength!

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** **Targeted panel** for well-defined genetically heterogeneous disorders (hereditary cancer, cardiomyopathies, channelopathies); **Trio-WES / Rapid Trio-WGS** for NICU/PICU critically ill infants (rWGS turnaround 3–7 days, altering acute clinical management in ~30–50% of diagnosed neonates!) and unexplained neurodevelopmental/syndromic disorders.
- **Workflow / Result Interpretation:** Always evaluate coverage metrics (e.g., % bases at $\ge 20\times$), check for gene-specific technical blind spots (pseudogenes, GC-rich exons, repeat expansions), interpret variants using ClinGen VCEP disease-specific rules, and schedule periodic reanalysis of negative exomes/genomes.

| Sequencing Modality | Genome Coverage & Depth | Key Variant Classes Detected | Major Technical Blind Spots | Optimal Clinical Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **Sanger Sequencing** | 1 amplicon (~600–900 bp) | SNVs, small indels ($\ge 15\text{–}20\%$ VAF) | Low-level mosaicism (<15%), exon CNVs, large SVs | Familial single-site cascade testing, orthogonal NGS confirmation, pseudogene LR-PCR |
| **Digital PCR (ddPCR)** | 1–4 targeted loci | Ultra-low VAF SNVs (**0.01–0.1%**), precise CNV | Strictly hypothesis-driven (cannot discover novel variants) | Liquid biopsy ctDNA (*EGFR/KRAS*), low-level somatic mosaicism (*PIK3CA*), *SMN1/2* copy number |
| **Targeted NGS Panel** | 10–500 genes (100×–1,000×) | SNVs, small indels, exon-level CNVs (with depth normalization) | Genes outside panel, deep intronic/regulatory, balanced SVs | Hereditary cancer, cardiomyopathy, arrhythmia, somatic tumor profiling |
| **Short-Read WES** | ~1.5% genome (80×–120×) | Coding SNVs, canonical splice, medium/large CNVs | Deep intronic, non-coding regulatory, balanced SVs, repeat expansions, GC-rich exons | First-tier pediatric DD/ID, congenital anomalies, undiagnosed Mendelian syndromes |
| **Short-Read WGS** | ~100% genome (30×–40×) | Coding + deep intronic SNVs, CNVs, balanced SVs, mtDNA, select STRs | Very long repeats, extreme pseudogene homology (less sensitive for <10% mosaicism) | Rapid NICU/PICU diagnosis, WES-negative cases, comprehensive single-test genetics |
| **Long-Read WGS (HiFi/ONT)** | ~100% genome (10–100+ kb reads) | All of WGS + **direct phasing, pseudogenes, giant STRs, native 5mC methylation** | Higher cost, evolving clinical validation pipelines | Dark genes (*PKD1, CYP21A2, PMS2*), complex SVs, repeat expansions, imprinting + WGS |

```mermaid
flowchart TD
    A["Patient DNA + Standardized HPO Phenotype"] --> B["Library Prep & NGS Sequencing (FASTQ)"]
    B --> C["Read Alignment to GRCh38 (BWA-MEM2 -> BAM/CRAM)"]
    C --> D["Variant Calling (GATK/DeepVariant SNVs + CNV/SV Callers -> VCF)"]
    D --> E["Annotation & Filtering (gnomAD, ClinVar, SpliceAI, REVEL, Inheritance)"]
    E --> F["ACMG/AMP-ClinGen SVI Bayesian Point Classification"]
    F --> G{"Classification Tier?"}
    G -- ">=10 pts (Pathogenic) or 6-9 pts (LP)" --> H["Orthogonal Check if Low Quality -> Clinical Report & Cascade Testing"]
    G -- "0-5 pts (VUS)" --> I["Consider Trio Phasing, RNA-seq, or EpiSign; Do Not Act Surgically"]
    G -- "Negative" --> J["Check Coverage Blind Spots / Pseudogenes -> Reanalysis in 2-3 yrs or Long-Read WGS"]
```

!!! tip "Clinical Pearl — Why ClinGen SVI Downgraded PM2 to Supporting"
    Because rare private benign variants are abundant across the human genome, simple absence from gnomAD (**PM2**) no longer justifies Moderate (+2 pts) evidence alone; under ClinGen SVI guidance, **PM2_Supporting (+1 pt)** prevents over-calling benign private missense variants as Likely Pathogenic.

!!! info "Vietnamese Clinical Evidence — Author's Research Spotlight"
    In real-world Vietnamese oncology practice, obtaining sufficient tumor tissue for comprehensive molecular profiling in advanced non-small cell lung cancer (NSCLC) is frequently limited by biopsy accessibility and sample exhaustion. Co-authored by **Dr. Thanh-Thanh Thi Nguyen**, large-scale Vietnamese clinical validation demonstrated that **ultra-deep targeted massive parallel sequencing (NGS) of plasma cell-free DNA (cfDNA/ctDNA)**—leveraging high sequencing depth and error-suppressed consensus calling—enables reliable, non-invasive profiling of clinically actionable oncogenic drivers (such as *EGFR*, *KRAS*, and *ALK* alterations) directly from liquid biopsy to guide targeted therapy selection.

    - **Citation:** Tran LS, Nguyen QTT, Nguyen CV, Thanh-Thanh Thi Nguyen, et al. *Ultra-deep massive parallel sequencing of plasma cell-free DNA enables large-scale profiling of driver mutations in Vietnamese patients with advanced non-small cell lung cancer.* *Front Oncol*. 2020;10. [DOI: 10.3389/fonc.2020.01351](https://doi.org/10.3389/fonc.2020.01351)

### 3. Case Study & Clinical Reasoning
> **Clinical Vignette:** A 9-year-old girl presents with asymmetric overgrowth of the right leg, epidermal nevi, and lymphatic-venous malformations (CLOVES syndrome phenotype). Standard peripheral blood WES is completely normal. Biopsy of affected overgrown tissue undergoes ultra-deep targeted NGS (2,000×) and confirmatory **ddPCR**, detecting a known activating somatic variant in *PIK3CA* (`c.3140A>G`, `p.His1047Arg`) at **4.2% VAF** in affected tissue (0.0% in blood).
>
> **Diagnostic & Management Reasoning:** *PIK3CA*-Related Overgrowth Spectrum (**PROS**) results from post-zygotic somatic mosaicism that is lethal in the constitutional germline state and absent in peripheral blood leukocytes. Conventional Sanger sequencing (limit of detection ~15–20% VAF) and standard 100× blood WES both miss a 4.2% tissue-confined variant. Selecting **affected tissue** paired with **high-depth NGS or ddPCR** establishes the molecular diagnosis immediately, unlocking FDA-approved targeted PI3K$\alpha$ inhibitor therapy (**alpelisib**) with dramatic clinical improvement and reassuring the parents of near-zero recurrence risk.
>
> **Case Study Evidence & Citations:** *Illustrative teaching case modeled on clinical tissue-mosaicism ddPCR/deep-NGS cohorts and targeted PI3K$\alpha$ inhibition in CLOVES / PIK3CA-Related Overgrowth Spectrum ([OMIM #612918](https://omim.org/entry/612918)).* Supporting evidence: Venot Q et al., Targeted therapy (alpelisib) in patients with *PIK3CA*-related overgrowth syndrome (*Nature* 2018; [PMID: 29925944](https://pubmed.ncbi.nlm.nih.gov/29925944/)); Manickam K et al., ACMG Clinical Practice Guideline on Pediatric Exome and Genome Sequencing (*Genet Med* 2021; [PMID: 34211152](https://pubmed.ncbi.nlm.nih.gov/34211152/)).

---

## Self-Assessment & Quick Review

??? question "Question 1: Using the ClinGen SVI Bayesian point system (Supporting = +1, Moderate = +2, Strong = +4, Very Strong = +8; LP = 6–9 pts, P >= 10 pts), how would a *de novo* (PS2, +4) nonsense variant causing NMD in a haploinsufficient gene (PVS1, +8) that is absent from gnomAD (PM2_Supporting, +1) be classified?"
    **Answer:** Total score = **8 (PVS1) + 4 (PS2) + 1 (PM2_Supporting) = 13 points ($\ge 10$ points) $\rightarrow$ Pathogenic.** Even without PS2, `PVS1 (+8) + PM2_Supporting (+1) = 9 points`, which classifies as **Likely Pathogenic** (6–9 points), demonstrating why the quantitative Bayesian framework elegantly accommodates PM2 downgrade!

??? question "Question 2: A critically ill 5-day-old neonate in the NICU has intractable neonatal seizures, severe lactic acidosis, and hypotonia. Why is Rapid Trio-WGS (rWGS) preferred over sequential karyotype -> CMA -> gene panel?"
    **Answer:** Rapid Trio-WGS (turnaround 3–7 days) interrogates SNVs, indels, CNVs, structural variants, and mtDNA **simultaneously** across the infant and both parents, immediately confirming *de novo* or *in trans* biallelic inheritance without wasting critical weeks on sequential tests. In NICU cohorts, rWGS achieves ~30–50% diagnostic yield and directly alters acute management (e.g., vitamin-responsive epilepsies, avoiding toxic drugs like valproate in *POLG*, or guiding metabolic/surgical decisions).


---

## References & Further Reading

1. Richards S, Aziz N, Bale S, et al. Standards and guidelines for the interpretation of sequence variants: a joint consensus recommendation of the ACMG and AMP. *Genet Med*. 2015;17(5):405–424. [PMID: 25741868](https://pubmed.ncbi.nlm.nih.gov/25741868/)
2. Tavtigian SV, Harrison SM, Boucher KM, Biesecker LG. Fitting a naturally scaled point system to the ACMG/AMP variant classification guidelines. *Hum Mutat*. 2020;41(10):1734–1737. [PMID: 32720330](https://pubmed.ncbi.nlm.nih.gov/32720330/)
3. Manickam K, McClain MR, Demmer LA, et al. Exome and genome sequencing for pediatric patients with congenital anomalies or intellectual disability: an evidence-based clinical guideline of the ACMG. *Genet Med*. 2021;23(11):2029–2037. [PMID: 34211152](https://pubmed.ncbi.nlm.nih.gov/34211152/)
4. Venot Q, Blanc T, Rabia SH, et al. Targeted therapy in patients with *PIK3CA*-related overgrowth syndrome. *Nature*. 2018;558(7711):540–546. [PMID: 29925944](https://pubmed.ncbi.nlm.nih.gov/29925944/)
5. Clinical Genome Resource (ClinGen) Sequence Variant Interpretation (SVI) Working Group & Bayesian Calibration Guidelines: [clinicalgenome.org](https://clinicalgenome.org/)
6. Tran LS, Nguyen QTT, Nguyen CV, Thanh-Thanh Thi Nguyen, et al. Ultra-deep massive parallel sequencing of plasma cell-free DNA enables large-scale profiling of driver mutations in Vietnamese patients with advanced non-small cell lung cancer. *Front Oncol*. 2020;10. [DOI: 10.3389/fonc.2020.01351](https://doi.org/10.3389/fonc.2020.01351)
