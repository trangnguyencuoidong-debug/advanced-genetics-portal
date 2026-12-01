# 2.6–2.8 MLPA, TP-PCR & Fetal DNA in Maternal Blood

!!! abstract "Study Status"
    - **Status:** [ ] Not Started | [ ] In Progress | [ ] Completed
    - **Primary References:** Schouten JP et al. MLPA Methodology (*Nucleic Acids Res* 2002); Spector E et al. ACMG Technical Standard for Fragile X (*FMR1*) Testing (*Genet Med* 2021); Dungan JS et al. ACMG Noninvasive Prenatal Screening (NIPS) Evidence-Based Guideline (*Genet Med* 2023); ACOG Practice Bulletin #226 (Screening for Fetal Chromosomal Abnormalities, 2020/2023).

## 2.6. Multiplex Ligation-Dependent Probe Amplification (MLPA)

### 1. Core Concepts
- **Mechanism / Principle:** **MLPA** detects exon-level copy-number variations (deletions/duplications of 1 or more exons) across up to ~50 target sequences in a single tube. Each target requires **two adjacent half-probes** that hybridize side-by-side onto genomic DNA; a thermostable DNA ligase joins the two half-probes **only if there is perfect complementarity right at the ligation junction**. All ligated probes share universal PCR primer ends, so a single PCR primer pair amplifies all targets proportionally, separated by stuffer-sequence length via capillary electrophoresis. Relative peak ratios (Dosage Quotient, DQ) are normalized against control probes: **normal diploid = `0.80–1.20`** (~1.0), **heterozygous deletion = `0.40–0.65`** (~0.5), **heterozygous duplication = `1.30–1.65`** (~1.5), **homozygous deletion = `0.00`**.
  - **Methylation-Specific MLPA (MS-MLPA)** splits the reaction in two: one aliquot measures copy number, while the second is digested with the methylation-sensitive restriction enzyme *HhaI* (which cleaves unmethylated `GCGC` sites but spares methylated sites), simultaneously measuring **both CNV and DNA methylation** (essential for Prader-Willi, Angelman, Beckwith-Wiedemann, and Silver-Russell syndromes, plus somatic *MLH1* promoter hypermethylation!).
- **Associated Genes / Markers / Algorithms:** Classic MLPA indications: *DMD* (deletions/duplications cause ~75% of Duchenne/Becker MD!), *SMN1/SMN2* (homozygous exon 7 deletion causes ~95% of SMA), *PMP22* (1.4 Mb duplication in CMT1A / deletion in HNPP), *BRCA1/BRCA2* and *MSH2/MLH1/EPCAM* large exon rearrangements, *HBA1/HBA2* ($\alpha$-thalassemia deletions), *CYP21A2* (CAH), and *VHL*/*APC*.
- **Key Clinical or Technical Pearls:** **Single-exon apparent "deletion" on MLPA is a classic trap!** A benign SNP or pathogenic point mutation sitting directly at the probe ligation junction prevents ligation and mimics a single-exon deletion (`DQ ≈ 0.5`). **Always confirm any single-probe/single-exon MLPA deletion by Sanger sequencing** across the probe binding site (or an independent method like qPCR/NGS) before reporting!

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** First-line test for *DMD*, *SMN1/SMN2*, *PMP22*, *HBA1/HBA2*, and imprinting disorders (MS-MLPA); mandatory adjunct to Sanger/panel sequencing in genes with frequent multi-exon deletions (*BRCA1*, *EPCAM/MSH2*, *LDLR*, *VHL*).
- **Workflow / Result Interpretation:** Run with $\ge 3$ healthy reference controls in every batch; verify quality-control fragments (`Q-fragments`, `D-fragments`), inspect DQ ratios, and Sanger-verify every isolated single-exon drop.

## 2.7. Microsatellites and TP-PCR in DNA Repeat Expansion Diseases

### 1. Core Concepts
- **Mechanism / Principle:** Over 50 inherited neurogenetic diseases are caused by unstable **Short Tandem Repeat (STR / microsatellite)** expansions (trinucleotide, tetranucleotide, pentanucleotide, or hexanucleotide repeats) that undergo DNA polymerase slippage and secondary hairpin/G-quadruplex formation during replication or repair. Standard flanking PCR fails on large GC-rich expansions (e.g., *FMR1* full mutation $>200$ CGG, *DMPK* $>1,000$ CTG, *C9orf72* $>500$ GGGGCC) because expanded alleles fail to amplify (**allelic dropout**), producing a false-normal homozygous peak in females or no product in males!
  - **Triplet-Repeat Primed PCR (TP-PCR / RP-PCR)** solves this using **three primers**: (1) a fluorescently labeled flanking locus-specific primer, (2) a chimeric repeat-targeted primer that anneals randomly across multiple positions inside the repeat tract, and (3) a universal tail primer. Capillary electrophoresis yields a diagnostic **"sawtooth" (stutter) ladder pattern** extending rightward with 3-bp (or 4/6-bp) periodicity—confirming an expanded allele even when it exceeds 1,000 repeats!
  - In *FMR1* testing, **AGG interruptions** within the CGG tract act as molecular "anchors" stabilizing the repeat; mapping AGG interruptions via TP-PCR refines maternal premutation-to-full-mutation expansion risk during genetic counseling.
- **Associated Genes / Markers / Algorithms:** Landmark repeat expansion loci: *FMR1* (Fragile X, CGG; Normal 5–44, Intermediate 45–54, Premutation 55–200, Full Mutation $>200$ methylated), *HTT* (Huntington disease, CAG $\ge 40$ full penetrance, 36–39 reduced penetrance), *DMPK* (Myotonic dystrophy type 1, CTG $>50$), *CNBP* (DM2, CCTG), *FXN* (Friedreich ataxia, GAA intronic), *C9orf72* (ALS/FTD, GGGGCC), *ATXN1/2/3/7* (SCAs), *RFC1* (CANVAS, biallelic AAGGG).
- **Key Clinical or Technical Pearls:** **TP-PCR reliably detects the *presence* of an expansion, but cannot precisely size ultra-long repeats (>200–300 repeats) or assess CpG methylation status.** Therefore, positive *FMR1* TP-PCR (>200 CGG) is traditionally confirmed by **methylation-sensitive Southern blot** or **methylation-specific PCR / Long-Read Sequencing (PacBio HiFi / ONT)** to size full mutations and detect size/methylation mosaicism.

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Intellectual disability/autism (*FMR1*), premature ovarian insufficiency (FXPOI) or late-onset tremor/ataxia (FXTAS) in *FMR1* premutation carriers; adult-onset chorea (*HTT*); myotonia + cataracts + conduction block (*DMPK*); progressive spinocerebellar ataxia (*FXN*, SCAs); familial ALS/FTD (*C9orf72*). **Crucial:** Standard short-read WES **misses almost all repeat expansions**!
- **Workflow / Result Interpretation:** Combine standard flanking PCR (for exact sizing of normal/intermediate alleles) + TP-PCR (sawtooth expansion detection) $\pm$ Southern blot/long-read sequencing (for full-mutation sizing & methylation).

## 2.8. Fetal DNA Study in Maternal Blood

### 1. Core Concepts
- **Mechanism / Principle:** Maternal plasma contains fragmented **cell-free DNA (cfDNA)** (~150–170 bp), of which **~4–15% (Fetal Fraction, FF)** at 10–20 weeks' gestation originates from **apoptosis of placental syncytiotrophoblast cells** (cleared from maternal circulation within hours after delivery, so prior pregnancies do not contaminate subsequent tests!). **Noninvasive Prenatal Screening (NIPS / NIPT)** analyzes maternal cfDNA via massively parallel shotgun sequencing (MPSS, Z-score chromosome counting), targeted sequencing, or SNP-based allelic profiling.
  - **Analytical performance:** Sensitivity/Specificity for **Trisomy 21** exceeds **99.5% / 99.9%**, ~98% for Trisomy 18, and ~95–99% for Trisomy 13—vastly outperforming first-trimester serum biochemistry.
  - **ACMG 2023 Guidelines:** Strongly recommend NIPS over traditional serum screening for T21, T18, T13, and offer sex-chromosome aneuploidy (SCA) screening for all singleton and twin pregnancies; conditionally discuss 22q11.2 deletion screening, while cautioning against routine whole-genome rare autosomal trisomy (RAT) screening due to low PPV and high maternal anxiety.
  - **Noninvasive Prenatal Diagnosis (NIPD)** uses maternal cfDNA (via ddPCR or targeted NGS relative haplotype dosage [RHDO]) for definitive fetal *RHD* typing in RhD-negative mothers and select paternally inherited or *de novo* monogenic disorders (e.g., *FGFR3* achondroplasia/thanatophoric dysplasia).
- **Associated Genes / Markers / Algorithms:** Critical biological causes of **discordant (false-positive) NIPS**: (1) **Confined Placental Mosaicism (CPM)** (most common!); (2) **Vanishing twin** (demised aneuploid co-twin still shedding placental cfDNA for weeks); (3) **Maternal chromosomal mosaicism** (e.g., occult maternal `45,X/46,XX` or maternal copy-number duplication mimicking fetal trisomy!); and (4) **Occult maternal malignancy** (multiple simultaneous chaotic aneuploidies/CNVs from circulating tumor DNA [ctDNA]!).
- **Key Clinical or Technical Pearls:** **Low Fetal Fraction (<4%)**—most commonly caused by **high maternal BMI** (increased maternal adipocyte cfDNA dilution), early gestational age (<10 weeks), anticoagulants (LMWH), or **true fetal aneuploidy (specifically Trisomy 13, Trisomy 18, and digynic triploidy**, which have small hypoplastic placentas!)—yields a **"no-call"** result. **ACMG/ACOG warn that a persistent no-call due to low FF carries an elevated ~2–5% aneuploidy risk** and warrants detailed ultrasound + genetic counseling + consideration of diagnostic amniocentesis rather than simply ignoring it!

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Universal first-tier aneuploidy screening from $\ge 10$ weeks' gestation (singleton or twin); fetal *RHD* determination; targeted NIPD for paternal/de novo dominant skeletal dysplasias.
- **Workflow / Result Interpretation:** **NIPS is a SCREENING test, NEVER a diagnostic test!** Positive Predictive Value (**PPV**) depends heavily on maternal age/prior risk (e.g., PPV for T21 is ~90–95% at age 40, ~50–60% at age 25, and <20–30% for microdeletions like 22q11.2 or monosomy X!). **Every high-risk NIPS MUST be confirmed by invasive diagnostic testing (preferring amniocentesis over CVS to avoid repeating CPM!)** before any pregnancy-management decision.

| Specialized Technique | Molecular Target / Principle | Diagnostic Sweet Spot | Critical Technical Pitfall / Limitation |
| :--- | :--- | :--- | :--- |
| **MLPA / MS-MLPA** | Ligation-dependent exon dosage ($\pm$ *HhaI* methylation) | Exon-level CNVs (*DMD, SMN1, PMP22, BRCA1*); Imprinting (*15q11, 11p15*) | Single-exon drop may be a **point SNP at ligation site** (confirm by Sanger!); misses balanced SVs & SNVs |
| **TP-PCR (RP-PCR)** | Chimeric repeat-primed amplification + sawtooth ladder | Tandem repeat expansions (*FMR1, HTT, DMPK, FXN, C9orf72*) | Detects expansion presence, **cannot accurately size >200–300 repeats or methylation** (needs Southern/Long-Read) |
| **cfDNA NIPS (NIPT)** | Placental trophoblast cfDNA in maternal plasma ($\ge 10$ wks) | High-sensitivity screening for T21 (>99.5%), T18, T13, SCAs | **Screening only** (CPM, vanishing twin, maternal malignancy cause false positives; **low FF no-call = higher T13/T18/triploidy risk!**) |

```mermaid
flowchart TD
    A["Maternal Plasma cfDNA Screening - NIPS (>=10 Weeks)"] --> B{"NIPS Result Outcome?"}
    B -- "Low Risk" --> C["Routine Obstetric Ultrasound Surveillance (Residual Risk Remains)"]
    B -- "No-Call (Low Fetal Fraction <4%)" --> D["Check BMI / Gestational Age -> Detailed US + Repeat Draw or Diagnostic Test (Elevated T13/T18/Triploidy Risk)"]
    B -- "High Risk (T21 / T18 / T13 / SCA)" --> E["Genetic Counseling + Calculate Age-Adjusted PPV"]
    E --> F["Mandatory Diagnostic Confirmation (Prefer Amniocentesis to Bypass CPM)"]
    B -- "Multiple Chaotic Aneuploidies" --> G["Amniocentesis + Urgent Maternal Oncology Evaluation (Rule Out Occult Maternal Malignancy!)"]
```

!!! tip "Clinical Pearl — Multiple Chaotic Aneuploidies on NIPS = Screen the Mother for Cancer!"
    When NIPS reports simultaneous discordant gains/losses across multiple chromosomes (e.g., monosomy 13 + trisomy 18 + multiple subchromosomal CNVs) alongside a normal fetal ultrasound/amniocentesis, suspect **occult maternal malignancy** (most commonly lymphoma, breast, or colorectal cancer) shedding ctDNA into maternal plasma!

!!! info "Vietnamese Clinical Evidence — Author's Research Spotlight"
    Two peer-reviewed Vietnamese prenatal cfDNA studies co-authored by **Dr. Thanh-Thanh Thi Nguyen** directly illuminate both critical pitfalls and frontier applications of maternal plasma testing in clinical genetics:

    1. **Maternal Mosaic Monosomy X & Discordant SCA NIPT Calls:** In Vietnamese pregnant women, **maternal constitutional or age-related mosaic monosomy X (`45,X/46,XX`)** represents a major biological driver of discordant/false-positive sex-chromosome aneuploidy (SCA) NIPT results. Recognizing maternal mosaicism underscores why **maternal karyotyping/FISH evaluation and structured genetic counseling** are indispensable before attributing a high-risk monosomy X call solely to the fetus or proceeding with hasty pregnancy-management decisions.
       - **Citation:** Tran DC, Thanh-Thanh Thi Nguyen, Thi Hoang NL, et al. *High prevalence of maternal mosaic monosomy X in pregnant women in Vietnam.* *J Matern Fetal Neonatal Med*. 2023;36(1):2155044. [DOI: 10.1080/14767058.2022.2155044](https://doi.org/10.1080/14767058.2022.2155044)
    2. **Expanding cfDNA Beyond Aneuploidy to *De Novo* Dominant Monogenic Disorders:** Vietnamese clinical development and validation demonstrated the feasibility of **noninvasive prenatal testing for *de novo* autosomal dominant monogenic diseases** (encompassing severe skeletal dysplasias and developmental syndromes such as *FGFR3*, *COL1A1/COL1A2*, and RASopathies) directly from maternal plasma cfDNA, broadening early prenatal detection beyond common chromosomal trisomies.
       - **Citation:** Nguyen NY, Lu YT, Nguyen DA, Thanh-Thanh Thi Nguyen, et al. *Developing and validating noninvasive prenatal testing for de novo autosomal dominant monogenic diseases in Vietnam.* *Per Med*. 2023;20(5):425–433. [DOI: 10.2217/pme-2023-0076](https://doi.org/10.2217/pme-2023-0076)

### 3. Case Study & Clinical Reasoning
> **Clinical Vignette:** A 31-year-old G2P1 woman undergoes NIPS at 11+3 weeks' gestation. The report returns **"No-call / Uninterpretable"** due to a low fetal fraction of 2.6% despite a normal maternal BMI of 22 kg/m². A repeat NIPS draw at 13+2 weeks again fails with a fetal fraction of 2.8%. Detailed anatomical ultrasound at 15 weeks reveals severe symmetric fetal growth restriction (IUGR), a small thin placenta, holoprosencephaly, and polydactyly.
>
> **Diagnostic & Management Reasoning:** Repeated low fetal fraction (<4%) in a lean patient is a classic clinical red flag for **placental hypoplasia associated with Trisomy 13, Trisomy 18, or digynic triploidy** (`69,XXX`). Rather than attempting a third NIPS draw, immediate genetic counseling and **diagnostic amniocentesis** with rapid **QF-PCR + karyotype/CMA** are indicated. Amniocentesis confirms **Trisomy 13 (`47,XY,+13`)**, illustrating why low-FF "no-call" results must never be treated as benign "reassuring" results!
>
> **Case Study Evidence & Citations:** *Illustrative prenatal teaching case modeled on large NIPS low-fetal-fraction outcome studies demonstrating elevated Trisomy 13, Trisomy 18, and triploidy risk among persistent no-call results.* Supporting evidence: Dungan JS et al., ACMG Evidence-Based Clinical Guideline on Noninvasive Prenatal Screening (NIPS) (*Genet Med* 2023; [PMID: 36524989](https://pubmed.ncbi.nlm.nih.gov/36524989/)); ACOG Practice Bulletin #226: Screening for Fetal Chromosomal Abnormalities.

---

## Self-Assessment & Quick Review

??? question "Question 1: MLPA testing for a woman with a strong family history of breast cancer reveals an isolated deletion of *BRCA1* exon 13 (`DQ = 0.52`), while exons 12 and 14 are normal (`DQ = 1.0`). What is the mandatory next laboratory step before issuing a Pathogenic deletion report?"
    **Answer:** Perform **orthogonal Sanger sequencing across the *BRCA1* exon 13 MLPA probe binding and ligation site** (or an independent CNV assay such as qPCR/targeted NGS depth analysis). A benign polymorphism or a small sequence variant sitting right at the ligation junction blocks probe ligation and produces a false-positive single-exon deletion signal on MLPA.

??? question "Question 2: A 4-year-old boy with developmental delay, macrocephaly, and autistic features undergoes Trio-WES, which returns completely negative. Why should *FMR1* CGG repeat testing via TP-PCR still be ordered?"
    **Answer:** **Fragile X syndrome** is caused by expansion of a CGG trinucleotide repeat (>200 repeats, hypermethylated) in the **5' UTR of *FMR1***. Standard short-read WES fails to capture and align long GC-rich 5' UTR repeat expansions, making **TP-PCR (plus methylation sizing)** a mandatory companion first-tier test alongside CMA/WES in unexplained male (and female) intellectual disability/ASD.


---

## References & Further Reading

1. Schouten JP, McElgunn CJ, Waaijer R, Zwijnenburg D, Diepvens F, Pals G. Relative quantification of 40 nucleic acid sequences by multiplex ligation-dependent probe amplification (MLPA). *Nucleic Acids Res*. 2002;30(12):e57. [PMID: 12060695](https://pubmed.ncbi.nlm.nih.gov/12060695/)
2. Spector E, Behlmann A, Kronquist K, et al. Laboratory testing for fragile X, 2021 revision: a technical standard of the ACMG. *Genet Med*. 2021;23(5):799–812. [PMID: 33795824](https://pubmed.ncbi.nlm.nih.gov/33795824/)
3. Dungan JS, Klugman S, Darilek S, et al. Noninvasive prenatal screening (NIPS) for fetal chromosome abnormalities in a general-risk population: An evidence-based clinical guideline of the ACMG. *Genet Med*. 2023;25(2):100336. [PMID: 36524989](https://pubmed.ncbi.nlm.nih.gov/36524989/)
4. Hunter JE, Berry-Kravis E, Hipp H, Todd PK. *FMR1* Disorders. *GeneReviews*. [NBK1384](https://www.ncbi.nlm.nih.gov/books/NBK1384/)
5. American College of Obstetricians and Gynecologists (ACOG) Practice Bulletin #226: Screening for Fetal Chromosomal Abnormalities (2020/2023).
6. Tran DC, Thanh-Thanh Thi Nguyen, Thi Hoang NL, et al. High prevalence of maternal mosaic monosomy X in pregnant women in Vietnam. *J Matern Fetal Neonatal Med*. 2023;36(1):2155044. [DOI: 10.1080/14767058.2022.2155044](https://doi.org/10.1080/14767058.2022.2155044)
7. Nguyen NY, Lu YT, Nguyen DA, Thanh-Thanh Thi Nguyen, et al. Developing and validating noninvasive prenatal testing for de novo autosomal dominant monogenic diseases in Vietnam. *Per Med*. 2023;20(5):425–433. [DOI: 10.2217/pme-2023-0076](https://doi.org/10.2217/pme-2023-0076)
