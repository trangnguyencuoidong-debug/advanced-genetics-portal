# 1.5.1–1.8 Mendelian Inheritance

!!! abstract "Study Status"
    - **Status:** [ ] Not Started | [ ] In Progress | [ ] Completed
    - **Primary References:** Bennett RL et al. NSGC Standardized Human Pedigree Nomenclature Update (*J Genet Couns* 2022); Nussbaum RL et al. *Thompson & Thompson Genetics in Medicine* (9th ed., 2023); Online Mendelian Inheritance in Man (OMIM); ClinGen Gene-Disease Validity & Inheritance Curations.

## 1.5.1. Phases of Mendelian Genetics

### 1. Core Concepts
- **Mechanism / Principle:** Classical Mendelian genetics rests on Mendel's laws of **Segregation** (the two alleles at a locus separate equally during meiosis so each gamete carries one allele) and **Independent Assortment** (alleles on non-homologous chromosomes segregate independently, modified by genetic linkage and recombination when loci lie close on the same chromosome). In modern clinical genetics, establishing **allelic phase**—whether two heterozygous variants in the same gene lie on the same chromosome (*in cis*) or on opposite homologous chromosomes (*in trans*)—is essential to confirm biallelic inheritance.
- **Associated Genes / Markers / Algorithms:** Linkage analysis (LOD score $\ge 3.0$ confirms linkage), haplotype phasing via parental trio segregation, long-read sequencing (PacBio HiFi / Oxford Nanopore), or read-backed phasing when variants sit within the same sequencing read pair.
- **Key Clinical or Technical Pearls:** Finding two pathogenic variants in an autosomal recessive gene (e.g., *CFTR* or *ABCA4*) in a single proband does **not** prove disease until *trans* configuration is confirmed (biallelic state); if both variants lie *in cis* (a complex allele), the patient is merely an unaffected carrier!

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Mandatory whenever two heterozygous variants are detected in a recessive disease gene, when assessing ACMG/AMP criterion **PM3** (detected *in trans* with a pathogenic variant), or when distinguishing a *de novo* pathogenic event from inherited alleles.
- **Workflow / Result Interpretation:** Perform targeted parental testing (Sanger or trio-WES) to confirm one variant is maternally inherited and the other paternally inherited; if parents are unavailable, use long-read sequencing or cDNA/RNA phasing to establish phase directly.

## 1.6. Autosomal Dominant Inheritance

### 1. Core Concepts
- **Mechanism / Principle:** A single pathogenic variant on one copy of an autosomal gene suffices to produce the phenotype (heterozygotes are affected). Molecular mechanisms include **haploinsufficiency** (loss of 50% functional protein, e.g., *LDLR*, *FBN1* null alleles), **dominant-negative effect** (mutant subunit poisons multimeric complexes, e.g., *COL1A1* glycine substitutions in osteogenesis imperfecta), and **gain-of-function** (constitutive activation or toxic aggregation, e.g., *FGFR3* in achondroplasia, *HTT* in Huntington disease).
- **Associated Genes / Markers / Algorithms:** Classic AD disorders: *FBN1* (Marfan syndrome), *PKD1/PKD2* (ADPKD), *BRCA1/BRCA2* (HBOC), *MYH7/MYBPC3* (HCM), *NF1* (Neurofibromatosis type 1), *FGFR3* (Achondroplasia).
- **Key Clinical or Technical Pearls:**
  - **Vertical transmission**, equal sex incidence, **male-to-male transmission** (excluding X-linked inheritance), and **50% recurrence risk** per pregnancy for an affected heterozygote.
  - Clinical confounders include **reduced/age-dependent penetrance** (e.g., *BRCA1*, *MYBPC3*, *HTT*), **variable expressivity** (e.g., *NF1*, *FBN1*), high **de novo mutation rate** (e.g., >80% in achondroplasia, linked to advanced paternal age via selfish spermatogonial selection), and **parental germline mosaicism** (1–5% recurrence risk despite negative parental blood testing).

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Multi-generational pedigrees with vertical transmission, or sporadic severe dominant presentations suggestive of a *de novo* variant.
- **Workflow / Result Interpretation:** Examine apparently "unaffected" parents carefully (clinical exam, imaging, targeted testing) to distinguish true *de novo* mutations from reduced penetrance or mild expressivity; remember that apparent skipping of a generation in AD disease is caused by incomplete penetrance.

## 1.7. Recessive Autosomal Inheritance

### 1. Core Concepts
- **Mechanism / Principle:** Both alleles of an autosomal gene must harbor pathogenic variants (homozygous or **compound heterozygous** *in trans*) to manifest disease, typically via **loss-of-function** of an enzyme, transporter, or structural protein (where a single wild-type allele provides ~50% activity, sufficient for normal physiology in heterozygous carriers).
- **Associated Genes / Markers / Algorithms:** Classic AR disorders: *CFTR* (Cystic fibrosis), *SMN1* (Spinal muscular atrophy), *PAH* (Phenylketonuria), *HBB* (Beta-thalassemia/Sickle cell disease), *GJB2* (DFNB1 nonsyndromic deafness), *CYP21A2* (21-hydroxylase deficiency). Hardy-Weinberg equilibrium ($p^2 + 2pq + q^2 = 1$) estimates carrier frequency ($2pq \approx 2q$) from disease prevalence ($q^2$).
- **Key Clinical or Technical Pearls:**
  - **Horizontal pedigree pattern** (affected siblings in a single generation with unaffected carrier parents); **25% affected**, **50% unaffected carrier**, and **25% unaffected non-carrier** per pregnancy.
  - **Consanguinity** increases the probability of homozygosity by descent (**autozygosity**) for rare recessive alleles, especially when disease prevalence is very low; however, **pseudodominance** occurs when an affected homozygote marries a carrier (50% affected offspring, mimicking AD inheritance!).
  - **Uniparental isodisomy (UPD)** can cause an AR disease when only *one* parent is a carrier (e.g., maternal isodisomy 7 causing *CFTR* homozygosity).

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Affected siblings with healthy parents, consanguineous unions, founder populations (e.g., Ashkenazi Jewish, Mediterranean, Southeast Asian thalassemia belts), and expanded preconception carrier screening.
- **Workflow / Result Interpretation:** Always verify *trans* phase via parental testing, check for **regions of homozygosity (ROH)** on SNP microarray/WES to prioritize candidate AR genes in consanguineous families, and remember that a heterozygous unaffected sibling of an AR proband has a **2/3 probability of being a carrier** (conditional Bayesian risk excluding the affected 1/4).

## 1.8. X-linked Inheritance

### 1. Core Concepts
- **Mechanism / Principle:** Genes on the X chromosome display asymmetric transmission because males are **hemizygous** (`XY`, one X copy) whereas females carry two X copies (`XX`) subject to random embryonic **X-chromosome inactivation (XCI / Lyonization)** initiated by the lncRNA *XIST* at Xq13.2.
  - **X-linked Recessive (XLR):** Primarily affects hemizygous males; transmitted through unaffected or mildly manifesting heterozygous carrier females. **Zero male-to-male transmission**; affected males transmit the variant to **100% of daughters** (obligate carriers) and **0% of sons**.
  - **X-linked Dominant (XLD):** Affects both sexes, with females typically ~2× more frequently affected and often milder than males; some XLD conditions exhibit **male embryonic lethality** (e.g., *MECP2* Rett syndrome, *IKBKG* Incontinentia pigmenti, *PORCN* Goltz syndrome), yielding pedigrees with affected females and increased male miscarriages.
- **Associated Genes / Markers / Algorithms:** XLR: *DMD* (Duchenne/Becker muscular dystrophy), *F8/F9* (Hemophilia A/B), *GLA* (Fabry disease), *OTC* (Ornithine transcarbamylase deficiency), *FMR1* (Fragile X, dynamic X-linked). XLD: *PHEX* (X-linked hypophosphatemic rickets), *MECP2* (Rett syndrome), *COL4A5* (Alport syndrome), *GLA* (increasingly recognized as X-linked with high female penetrance).
- **Key Clinical or Technical Pearls:** Modern clinical genetics increasingly discourages strict binary "X-linked recessive vs. dominant" labels for disorders like **Fabry disease (*GLA*)**, **OTC deficiency**, and **Alport syndrome (*COL4A5*)**, because heterozygous females frequently develop significant clinical manifestations due to **skewed X-inactivation** (favoring the mutant X) or cellular mosaicism. Females carrying *DMD* variants still carry an ~8–18% lifetime risk of dilated cardiomyopathy and require periodic cardiac surveillance!

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Pedigrees showing affected maternal uncles/nephews with absence of father-to-son transmission, or female-only neurodevelopmental/dermatological syndromes along Blaschko's lines (functional XCI mosaicism).
- **Workflow / Result Interpretation:** Apply **Bayesian risk calculation** (combining pedigree prior probability with conditional biomarker/enzyme data like maternal CK in *DMD* or factor VIII levels in *F8* when mutation testing is unavailable); never reassure a female heterozygote in *DMD*, *GLA*, *COL4A5*, or *OTC* as a completely risk-free "silent carrier."

| Inheritance Pattern | Pedigree Hallmark | Offspring Risk (Classic Mating) | Key Pitfalls & Modifiers | Landmark Gene Examples |
| :--- | :--- | :--- | :--- | :--- |
| **Autosomal Dominant (AD)** | Vertical transmission; male-to-male present; M ≈ F | 50% affected (Aa × aa) | Incomplete penetrance, variable expressivity, *de novo* mutations, germline mosaicism | *FBN1*, *BRCA1*, *MYBPC3*, *PKD1*, *FGFR3* |
| **Autosomal Recessive (AR)** | Horizontal (sibship); unaffected carrier parents; consanguinity enriches risk | 25% affected, 50% carrier, 25% wild-type (Aa × Aa) | Pseudodominance, *cis* complex alleles (must phase!), uniparental isodisomy (UPD) | *CFTR*, *SMN1*, *HBB*, *GJB2*, *CYP21A2* |
| **X-linked Recessive (XLR)** | Affected males via carrier mothers; **no male-to-male** | Carrier mother: 50% sons affected, 50% daughters carriers. Affected father: 100% daughters carriers, 0% sons | Manifesting female heterozygotes (skewed XCI, Turner `45,X`, X-autosome translocation) | *DMD*, *F8*, *F9*, *OTC*, *ABCD1* |
| **X-linked Dominant (XLD)** | Affected fathers pass to **100% daughters, 0% sons**; females often ~2× affected | Affected mother: 50% any child. Affected father: 100% daughters, 0% sons | Male lethality (*MECP2*, *IKBKG*); milder variable phenotype in females due to XCI | *PHEX*, *MECP2*, *IKBKG*, *COL4A5* |

```mermaid
flowchart TD
    A["3-Generation Pedigree Analysis"] --> B{"Male-to-Male Transmission Present?"}
    B -- "Yes" --> C["Excludes X-Linked & Mitochondrial Inheritance"]
    C --> D{"Vertical Across Generations?"}
    D -- "Yes" --> E["Autosomal Dominant (Check Penetrance & Expressivity)"]
    D -- "No (Single Sibship / Consanguinity)" --> F["Autosomal Recessive (Confirm In-Trans Phase)"]
    B -- "No" --> G{"Affected Father Transmits to 100% Daughters & 0% Sons?"}
    G -- "Yes" --> H["X-Linked Dominant (Evaluate Male Lethality / XCI)"]
    G -- "No" --> I{"Predominantly Males Affected via Maternal Lineage?"}
    I -- "Yes" --> J["X-Linked Recessive (Screen Manifesting Female Carriers)"]
    I -- "No" --> K["Evaluate AD with Reduced Penetrance, AR, or Mitochondrial"]
```

!!! tip "Clinical Pearl — Always Confirm *In Trans* Phase Before Calling Biallelic AR Disease"
    Two pathogenic variants in an autosomal recessive gene on a proband-only report do **not** confirm a diagnosis until parental testing or long-read phasing proves they are located on opposite chromosomes (*in trans*).

### 3. Case Study & Clinical Reasoning
> **Clinical Vignette:** A 7-year-old boy presents with progressive proximal muscle weakness, Gowers' sign, calf pseudohypertrophy, and serum creatine kinase (CK) of 18,400 U/L. MLPA identifies an out-of-frame deletion of exons 45–50 in *DMD*. His 32-year-old mother has normal strength, a mildly elevated CK (310 U/L), and no family history of muscle disease; targeted maternal MLPA confirms she is heterozygous for the *DMD* exon 45–50 deletion.
>
> **Diagnostic & Management Reasoning:** Because the mother is a confirmed heterozygous carrier of an X-linked *DMD* deletion, each future male pregnancy carries a **50% risk of Duchenne muscular dystrophy**, and each female pregnancy carries a **50% risk of carrier status**. Crucially, maternal clinical management does **not** end with reproductive counseling: heterozygous *DMD* carriers face an **8–18% lifetime risk of dilated cardiomyopathy** (often independent of skeletal weakness) due to myocardial mosaicism from X-inactivation. Guidelines recommend baseline and periodic (every 3–5 years) **echocardiography or cardiac MRI** for the mother, alongside cascade testing for her sisters and maternal female relatives.
>
> **Case Study Evidence & Citations:** Illustrative teaching case modeled on X-linked *DMD* carrier cardiac surveillance cohorts ([OMIM #310200](https://omim.org/entry/310200)). Supporting evidence: Birnkrant DJ et al., Diagnosis and management of Duchenne muscular dystrophy, Part 2: Respiratory, cardiac, bone health, and orthopaedic management — including cardiac MRI/echocardiography surveillance for heterozygous *DMD* female carriers (*Lancet Neurol* 2018; [PMID: 29395990](https://pubmed.ncbi.nlm.nih.gov/29395990/)); Arbelo E et al., 2023 ESC Guidelines for the Management of Cardiomyopathies (*Eur Heart J* 2023; [PMID: 37622657](https://pubmed.ncbi.nlm.nih.gov/37622657/)).

---

## Self-Assessment & Quick Review

??? question "Question 1: Two healthy parents have a child with autosomal recessive cystic fibrosis (*CFTR* compound heterozygote). What is the probability that their healthy 8-year-old daughter is a heterozygous carrier?"
    **Answer:** **2/3 (66.7%)**. Before knowing the daughter's phenotype, Mendelian segregation yields `1/4 AA : 2/4 Aa : 1/4 aa`. Because the daughter is phenotypically unaffected (excluding the `1/4 aa` affected genotype), the conditional probability that she is a carrier (`Aa`) is `(2/4) / (3/4) = 2/3`.

??? question "Question 2: A phenotypically female 6-year-old child presents with severe classic Duchenne muscular dystrophy (CK 16,000 U/L) and a heterozygous *DMD* deletion. Name three genetic mechanisms that explain full expression of an X-linked recessive disorder in a female."
    **Answer:** (1) **Extremely skewed X-chromosome inactivation (non-random Lyonization)** preferentially inactivating the normal X chromosome; (2) **Turner syndrome (`45,X`)** leaving the mutant X hemizygous; or (3) a **balanced X-autosome translocation** disrupting *DMD* at Xp21, in which cells selectively inactivate the intact normal X to preserve autosomal dosage balance (also consider homozygous/compound heterozygous *DMD* variants or `46,XY` complete androgen insensitivity).


---

## References & Further Reading

1. Birnkrant DJ, Bushby K, Bann CM, et al. Diagnosis and management of Duchenne muscular dystrophy, part 2: respiratory, cardiac, bone health, and orthopaedic management. *Lancet Neurol*. 2018;17(4):347–361. [PMID: 29395990](https://pubmed.ncbi.nlm.nih.gov/29395990/)
2. Arbelo E, Protonotarios A, Gimeno JR, et al. 2023 ESC Guidelines for the management of cardiomyopathies. *Eur Heart J*. 2023;44(37):3503–3626. [PMID: 37622657](https://pubmed.ncbi.nlm.nih.gov/37622657/)
3. Richards S, Aziz N, Bale S, et al. Standards and guidelines for the interpretation of sequence variants (ACMG/AMP). *Genet Med*. 2015;17(5):405–424. [PMID: 25741868](https://pubmed.ncbi.nlm.nih.gov/25741868/)
4. Bennett RL, French KS, Resta RG, Austin J. Practice resource-focused revision: Standardized pedigree nomenclature update centered on sex and gender inclusivity (NSGC). *J Genet Couns*. 2022;31(6):1238–1248.
5. Online Mendelian Inheritance in Man (OMIM — *DMD* #310200, *CFTR* #219700): [omim.org/entry/310200](https://omim.org/entry/310200)
