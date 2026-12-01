# 1.1–1.2.3 Introduction, DNA Structure, Gene & Gene Expression

!!! abstract "Study Status"
    - **Status:** [ ] Not Started | [ ] In Progress | [ ] Completed
    - **Primary References:** Nussbaum RL, McInnes RR, Willard HF. *Thompson & Thompson Genetics in Medicine* (9th ed., 2023); Strachan T, Read A. *Human Molecular Genetics* (5th ed.); Richards S et al. ACMG/AMP Sequence Variant Interpretation Standards (*Genet Med* 2015) & ClinGen SVI Bayesian Updates (2024–2025); MANE Select Collaboration (*Nature* 2022); ENCODE Project Consortium.

## 1.1. Introduction

### 1. Core Concepts
- **Mechanism / Principle:** Clinical genetics bridges molecular biology and patient care by translating variation across the ~3.05 billion base pairs of the human haploid genome (T2T-CHM13 / GRCh38 assemblies) into diagnosis, prognosis, cascade family screening, and precision therapy. Human genetic disorders are broadly organized into chromosomal disorders, single-gene (monogenic/Mendelian) disorders, mitochondrial disorders, epigenetic/imprinting disorders, and multifactorial (polygenic + environmental) traits.
- **Associated Genes / Markers / Algorithms:** Official nomenclature follows the HUGO Gene Nomenclature Committee (**HGNC**, italicized symbols such as *BRCA1*, *CFTR*, *FBN1*), **OMIM** (Online Mendelian Inheritance in Man) phenotype/gene identifiers, **HGVS** (Human Genome Variation Society) sequence variant nomenclature (e.g., `NM_000492.4:c.1521_1523del` / `p.Phe508del`), and **MANE Select** canonical transcripts for clinical reporting.
- **Key Clinical or Technical Pearls:** Approximately 20,000 protein-coding genes comprise only ~1.5% of the human genome, yet harbor ~85% of currently recognized Mendelian disease-causing variants; however, non-coding regulatory, deep intronic, and structural variants account for a growing fraction of previously unsolved rare diseases.

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Any patient presenting with congenital anomalies, neurodevelopmental delay, early-onset or familial malignancy, unexplained cardiomyopathy/arrhythmia, multisystemic syndromic features, consanguinity, or recurrent pregnancy loss warrants systematic genetic evaluation.
- **Workflow / Result Interpretation:** Combine a 3-generation pedigree and standardized **Human Phenotype Ontology (HPO)** phenotyping with phenotype-matched molecular testing, classifying sequence variants into the five-tier **ACMG/AMP–ClinGen** scale (Pathogenic, Likely Pathogenic, Variant of Uncertain Significance [VUS], Likely Benign, Benign).

## 1.2. Basic Structure of DNA

### 1. Core Concepts
- **Mechanism / Principle:** Deoxyribonucleic acid (DNA) is an antiparallel right-handed double helix (B-DNA) composed of deoxyribose-phosphate backbones linked by 3'→5' phosphodiester bonds and complementary nitrogenous base pairs stabilized by hydrogen bonds (**A=T** via 2 H-bonds; **G≡C** via 3 H-bonds) and base-stacking interactions. Genomic DNA is hierarchically compacted into chromatin: ~147 bp wrapped around an octamer of core histones (H2A, H2B, H3, H4) forms a nucleosome, further organized by linker histone H1 into euchromatin (transcriptionally active, gene-rich, early-replicating) and heterochromatin (condensed, repeat-rich, late-replicating).
- **Associated Genes / Markers / Algorithms:** DNA replication is semiconservative and catalyzed by DNA polymerases ($\alpha$, $\delta$, $\varepsilon$) with 3'→5' exonuclease proofreading (*POLE*, *POLD1*) and post-replication mismatch repair (*MLH1*, *MSH2*, *MSH6*, *PMS2*). Telomere maintenance relies on telomerase (*TERT*, *TERC*) and shelterin complex proteins (*TINF2*, *DKC1*).
- **Key Clinical or Technical Pearls:** High GC-content regions (such as CpG islands at 5' gene promoters or *FMR1* CGG repeats) have elevated melting temperatures ($T_m$), causing PCR dropout and lower read depth on standard short-read NGS; CpG dinucleotides are also mutational hotspots due to spontaneous deamination of 5-methylcytosine to thymine (C>T transitions).

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Understanding DNA chemical properties and chromatin architecture is critical when selecting assays for GC-rich exons (e.g., *PKD1* exon 1, *RPGR* ORF15, *FMR1* repeat region), assessing pseudogene interference, and diagnosing telomere biology disorders (dyskeratosis congenita, idiopathic pulmonary fibrosis).
- **Workflow / Result Interpretation:** Verify per-base read depth and mapping quality (MAPQ) across GC-rich and homologous regions; supplement standard exome sequencing with long-read sequencing, Sanger gap-filling, or repeat-primed PCR when structural or GC-rich blind spots exist.

## 1.2.1. The Gene

### 1. Core Concepts
- **Mechanism / Principle:** A human protein-coding gene is a functional genomic unit consisting of regulatory elements (core promoter with TATA/Inr box, proximal promoter, distal enhancers/silencers, insulators/TAD boundaries), a 5' untranslated region (5' UTR), coding **exons** interrupted by non-coding **introns**, and a 3' UTR containing the polyadenylation signal (`AAUAAA`). Canonical introns are flanked by invariant dinucleotide splice sites: **5' donor `GT`** (RNA `GU`) and **3' acceptor `AG`**, accompanied by a polypyrimidine tract and branch-point adenosine.
- **Associated Genes / Markers / Algorithms:** *DMD* (OMIM #300377, ~2.2 Mb, 79 exons) and *TTN* (363 exons) illustrate giant multi-exon genes prone to intragenic deletions/truncations, whereas *SRY* and *MC1R* are intronless genes. **MANE Select** and **MANE Plus Clinical** (NCBI/EMBL-EBI) standardize reference transcripts so clinical laboratories avoid discordant exon numbering and variant annotation.
- **Key Clinical or Technical Pearls:** Over 90% of human multi-exon genes undergo **alternative splicing**, generating tissue-specific isoforms. A truncating variant located in an exon skipped in the biologically relevant tissue isoform (low pext score in gnomAD) may be clinically benign despite appearing "loss-of-function" on a non-canonical transcript.

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Essential for accurate HGVS annotation, evaluating splicing impacts (SpliceAI, Pangolin, RNA-seq), and assessing whether a gene exhibits **haploinsufficiency** (pLI $\ge 0.9$, LOEUF $< 0.35$) or acts via dominant-negative / gain-of-function mechanisms.
- **Workflow / Result Interpretation:** Always anchor variant interpretation to the MANE Select transcript; check ClinGen Dosage Sensitivity curations and ClinGen SVI Splicing Subgroup guidelines (2023–2025) when classifying canonical or cryptic splice variants.

## 1.2.2. Transcription and Translation

### 1. Core Concepts
- **Mechanism / Principle:** **Transcription** by RNA polymerase II synthesizes pre-mRNA in the 5'→3' direction from the template (antisense) DNA strand. Co-transcriptional processing includes 5' 7-methylguanosine capping, spliceosome-mediated intron excision (U1, U2, U4/U6, U5 snRNPs), and 3' cleavage/polyadenylation. Mature mRNA is exported to the cytoplasm where **translation** occurs on 80S ribosomes: initiation begins at the AUG start codon (Kozak consensus), elongation decodes triplets using aminoacyl-tRNAs across the degenerate genetic code (64 codons: 61 sense, 3 stop codons `UAA`, `UAG`, `UGA`), and termination releases the polypeptide.
- **Associated Genes / Markers / Algorithms:** Key quality-control pathways include **nonsense-mediated mRNA decay (NMD)**, which degrades transcripts harboring a premature termination codon (PTC) located $>50\text{–}55$ nucleotides upstream of the final exon-exon junction. Spliceosome gene defects cause ribosomopathies/spliceosomopathies (e.g., *PRPF31* in retinitis pigmentosa; *SF3B1* in myelodysplastic syndromes).
- **Key Clinical or Technical Pearls:** Truncating variants in the **last exon** or last 50 bp of the penultimate exon typically **escape NMD**, producing a stable truncated protein that can exert severe dominant-negative or gain-of-function effects (classic example: *NOTCH2* in Hajdu-Cheney syndrome or *SOX10* in PCWH syndrome) rather than simple haploinsufficiency.

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Directly governs the application of ACMG/AMP criterion **PVS1** (null variant in a gene where loss of function is a known disease mechanism) and guides selection of mutation-specific therapies (e.g., exon-skipping antisense oligonucleotides such as eteplirsen in *DMD*, or splice-modulating small molecules such as risdiplam in *SMN2*).
- **Workflow / Result Interpretation:** Evaluate predicted NMD escape, reading-frame preservation (in-frame vs. frameshift deletions—the Monaco reading-frame rule in *DMD*), and presence of rescue alternative start codons before assigning PVS1 Very Strong weight.

| Sequence Variant Class | Molecular Consequence on mRNA / Protein | Typical NMD Trigger | Key ACMG/AMP & Clinical Implications |
| :--- | :--- | :--- | :--- |
| **Synonymous (Silent)** | Same amino acid; may disrupt exonic splicing enhancers (ESEs) or create cryptic splice sites | Usually No (unless aberrant splicing induces PTC) | Evaluate with SpliceAI before applying **BP7**; confirmed non-splicing impact supports benignity |
| **Missense** | Single amino acid substitution (conservative vs. non-conservative) | No | Requires calibrated *in silico* tools (REVEL, AlphaMissense) for **PP3/BP4**, functional data (**PS3**), and hotspot data (**PM1**) |
| **Nonsense / Frameshift** | Premature termination codon (PTC) via stop-gain or non-3n indel | Yes (if $>50\text{–}55$ nt upstream of last exon-exon junction) | Eligible for **PVS1** (scaled by NMD status and functional domain loss per ClinGen SVI PVS1 tree) |
| **Canonical Splice ($\pm 1,2$)** | Exon skipping, intron retention, or cryptic splice site activation | Depends on whether resulting transcript is out-of-frame | Apply ClinGen SVI Splicing Subgroup PVS1 decision tree; confirm via blood/fibroblast RT-PCR or RNA-seq |
| **In-frame Indel** | Loss or gain of $\ge 1$ amino acids without shifting reading frame | No | Often assessed under **PM4** (protein length change in non-repeat region); high pathogenicity in critical domains (e.g., *CFTR* `p.Phe508del`) |

```mermaid
flowchart TD
    A["Genomic DNA Variant (HGVS on MANE Select)"] --> B["Transcription & Pre-mRNA Splicing (RNA Pol II / Spliceosome)"]
    B --> C{"Splicing Disrupted (Canonical +/-1,2 or SpliceAI >= 0.2)?"}
    C -- "Yes" --> D["Aberrant Transcript (Exon Skipping / Cryptic Site)"]
    C -- "No" --> E["Mature mRNA Export to Cytoplasm"]
    D --> F{"Premature Stop >55 nt Before Last Exon Junction?"}
    E --> F
    F -- "Yes" --> G["Nonsense-Mediated Decay (NMD) -> Haploinsufficiency"]
    F -- "No" --> H["Ribosomal Translation -> Full-Length or Truncated Protein"]
    H --> I["Assess Missense, Gain-of-Function, or Dominant-Negative Effect"]
```

## 1.2.3. Regulation of Gene Expression

### 1. Core Concepts
- **Mechanism / Principle:** Gene expression is dynamically tuned across tissues and developmental stages through multilayered control: (1) **chromatin remodeling** (ATP-dependent SWI/SNF complexes such as *ARID1B*, *SMARCB1*); (2) **epigenetic marks** (histone acetylation by HATs opening chromatin; DNA methylation at promoter CpG islands silencing transcription); (3) **cis-regulatory architecture** (enhancers looping to promoters within CTCF/cohesin-delimited topologically associating domains [TADs]); and (4) **post-transcriptional regulation** by microRNAs (miRNAs), long non-coding RNAs (lncRNAs such as *XIST*), and RNA-binding proteins.
- **Associated Genes / Markers / Algorithms:** Chromatinopathy genes (*KMT2D* / *KDM6A* in Kabuki syndrome; *CHD7* in CHARGE syndrome; *CREBBP* / *EP300* in Rubinstein-Taybi syndrome; *NIPBL* / *SMC1A* in Cornelia de Lange syndrome). Enhanceropathies include **ZRS** (*SHH* limb enhancer) variants causing preaxial polydactyly and *SOX9* TAD boundary disruptions causing Cooks syndrome or sex reversal.
- **Key Clinical or Technical Pearls:** Structural variants (inversions, duplications, deletions) can cause severe Mendelian disease **without altering any coding exon** by breaking a TAD boundary and causing "enhancer hijacking" (ectopic activation of an adjacent developmental gene).

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Consider regulatory, enhancer, deep intronic, or chromatin-remodeling etiologies in exome-negative syndromic patients, congenital limb malformations, or suspected chromatinopathies.
- **Workflow / Result Interpretation:** Pair **Whole-Genome Sequencing (WGS)** with **RNA-seq** (detecting outlier expression, monoallelic expression, or aberrant splicing) and **episignature methylation arrays** (EpiSign), which resolve up to 30–50% of VUS in chromatinopathy genes by comparing genome-wide DNA methylation profiles against validated disorder signatures.

!!! tip "Clinical Pearl — When Exome Is Negative, Think Splicing & Regulation"
    A negative Whole-Exome Sequencing (WES) report does not exclude a monogenic disorder. Deep intronic variants creating pseudoexons, promoter/enhancer variants, TAD boundary disruptions, and repeat expansions require WGS, targeted RNA-seq, or methylation episignature profiling.

### 3. Case Study & Clinical Reasoning
> **Clinical Vignette:** A 6-year-old boy with global developmental delay, distinctive long palpebral fissures with eversion of the lateral lower eyelid, arched eyebrows, persistent fingertip pads, and mild coarctation of the aorta undergoes trio-WES. Testing reveals a *de novo* heterozygous missense variant in *KMT2D* (`c.15079C>T`, `p.Arg5027Cys`), initially classified as a Variant of Uncertain Significance (VUS) because *KMT2D* causes Kabuki syndrome predominantly through loss-of-function variants.
>
> **Diagnostic & Management Reasoning:** *KMT2D* encodes a histone H3 lysine 4 (H3K4) methyltransferase regulating transcriptional activation across developmental enhancers. Because Kabuki syndrome exhibits a highly specific genome-wide DNA methylation episignature in peripheral blood, targeted **EpiSign methylation testing** is ordered. The patient's sample matches the *KMT2D* Kabuki syndrome episignature with high specificity, providing strong functional evidence (**PS3**) that reclassifies the variant to **Likely Pathogenic**. This establishes a definitive diagnosis, initiates structured cardiology/audiology/immunology surveillance, and allows accurate recurrence-risk counseling (<1–2% due to potential parental germline mosaicism).
>
> **Case Study Evidence & Citations:** *Illustrative teaching case modeled on clinical EpiSign validation cohorts for Kabuki syndrome 1 ([OMIM #147920](https://omim.org/entry/147920)).* Supporting evidence: Aref-Eshghi E et al., Evaluation of DNA methylation episignatures for Mendelian neurodevelopmental disorders including *KMT2D* VUS reclassification (*Am J Hum Genet* 2020; [PMID: 32066535](https://pubmed.ncbi.nlm.nih.gov/32066535/)); Richards S et al., ACMG/AMP sequence variant interpretation standards (*Genet Med* 2015; [PMID: 25741868](https://pubmed.ncbi.nlm.nih.gov/25741868/)); *GeneReviews*: Kabuki Syndrome ([NBK1116](https://www.ncbi.nlm.nih.gov/books/NBK1116/)).

---

## Self-Assessment & Quick Review

??? question "Question 1: Why does a frameshift variant in the final exon of a disease gene often fail to qualify for full PVS1 (Very Strong) weight under ACMG/AMP–ClinGen guidelines?"
    **Answer:** A premature termination codon (PTC) located in the last exon (or within the final 50–55 nucleotides of the penultimate exon) generally **escapes nonsense-mediated mRNA decay (NMD)**. Rather than resulting in complete transcript degradation and haploinsufficiency, the mutant mRNA is translated into a C-terminally truncated protein. Unless the lost C-terminal region is proven to be critical for protein function (or spans >10% of the protein in a documented LoF region), ClinGen SVI PVS1 guidance mandates downgrading PVS1 strength (e.g., to Moderate or Supporting).

??? question "Question 2: A patient with classic Marfan syndrome has a negative exome for *FBN1*, yet blood RNA-seq shows 50% reduction in *FBN1* transcript abundance and inclusion of a 98-bp intronic pseudoexon. What molecular mechanism explains this finding?"
    **Answer:** A **deep intronic single-nucleotide variant** created a novel cryptic splice donor or acceptor site (or strengthened an intronic splicing enhancer), leading the spliceosome to include a 98-bp intronic sequence (**pseudoexon**) into the mature mRNA. Because 98 is not divisible by 3, it shifts the reading frame, introduces a premature termination codon, and triggers **NMD**, causing *FBN1* haploinsufficiency missed by exon-capture WES.


---

## References & Further Reading

1. Richards S, Aziz N, Bale S, et al. Standards and guidelines for the interpretation of sequence variants: a joint consensus recommendation of the ACMG and AMP. *Genet Med*. 2015;17(5):405–424. [PMID: 25741868](https://pubmed.ncbi.nlm.nih.gov/25741868/)
2. Tavtigian SV, Harrison SM, Boucher KM, Biesecker LG. Fitting a naturally scaled point system to the ACMG/AMP variant classification guidelines. *Hum Mutat*. 2020;41(10):1734–1737. [PMID: 32720330](https://pubmed.ncbi.nlm.nih.gov/32720330/)
3. Morales J, Pujar S, Loveland JE, et al. A joint NCBI and EMBL-EBI transcript set for clinical genomics and research (MANE Select). *Nature*. 2022;604(7905):310–315. [PMID: 35388217](https://pubmed.ncbi.nlm.nih.gov/35388217/)
4. Aref-Eshghi E, Kerkhof J, Pedro VP, et al. Evaluation of DNA methylation episignatures for diagnosis and phenotype correlations in 42 Mendelian neurodevelopmental disorders. *Am J Hum Genet*. 2020;106(3):356–370. [PMID: 32066535](https://pubmed.ncbi.nlm.nih.gov/32066535/)
5. Nussbaum RL, McInnes RR, Willard HF. *Thompson & Thompson Genetics in Medicine* (9th ed.). Elsevier; 2023. Clinical Genome Resource (ClinGen) SVI Working Group Guidance: [clinicalgenome.org](https://clinicalgenome.org/)
