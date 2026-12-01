# 10.1–10.5 Hemophilia, Thalassemias, Hemochromatosis, Porphyrias & PID

!!! abstract "Study Status"
    - **Status:** [ ] Not Started | [ ] In Progress | [ ] Completed
    - **Primary References:** Srivastava A et al. **WFH Guidelines for the Management of Hemophilia (3rd ed.)** (*Haemophilia* 2020) & FDA *F8/F9* AAV Gene Therapies (2022–2023); Frangoul H et al. **CRISPR-Cas9 *BCL11A* Gene Editing (Exa-cel / Casgevy) for $\beta$-Thalassemia** (*N Engl J Med* 2024); **EASL 2022 Clinical Practice Guidelines on Haemochromatosis** (*J Hepatol* 2022); Balwani M et al. **Givosiran (*ALAS1* siRNA) in Acute Hepatic Porphyria** (*N Engl J Med* 2020); Tangye SG et al. **IUIS 2024 Classification of Human Inborn Errors of Immunity** (*J Clin Immunol* 2024).

## 10.1. Hemophilia

### 1. Core Concepts
- **Mechanism / Principle:** **Hemophilia A (OMIM #306700, *F8*, Factor VIII deficiency, ~1:5,000 males, ~80–85% of hemophilia)** and **Hemophilia B (OMIM #306900, *F9*, Factor IX deficiency, ~1:30,000 males)** are **X-linked recessive** coagulation disorders (~30% *de novo*!). Clinical severity correlates closely with residual factor activity: **Severe (<1%)** (spontaneous hemarthroses, muscle/intracranial bleeds), **Moderate (1–5%)**, and **Mild (5–40%)**.
- **Associated Genes / Markers / Algorithms:**
  - **MAJOR TECHNICAL BLIND SPOT OF *F8*:** Nearly **45–50% of SEVERE Hemophilia A** is caused by a **recurrent homologous-recombination INVERSION of *F8* intron 22** (~40–45%) or **intron 1** (~2–5%)! **Standard short-read WES/NGS COMPLETELY MISSES *F8* intron 22/1 inversions!** First-tier molecular testing for severe Hemophilia A MUST be **Inverse Shifting-PCR (IS-PCR) / Long-Range PCR** (or Long-Read sequencing) for intron 22 & 1 inversions BEFORE sequencing *F8* exons!
  - **Inhibitor Risk Prediction:** Large deletions, nonsense variants, and intron 22 inversions confer the **highest risk (~30–40%) of neutralizing anti-Factor VIII inhibitors**!
  - **Precision Therapies:** **Emicizumab** (subcutaneous bispecific antibody mimicking Factor VIIIa—works even WITH inhibitors!), **FDA-approved AAV gene therapies** (**etranacogene dezaparvovec / Hemgenix** for Hemophilia B using the hyperactive *F9* **Padua** `p.Arg338Leu` variant; **valoctocogene roxaparvovec / Roctavian** for Hemophilia A!).
- **Key Clinical or Technical Pearls:** **Never dismiss heterozygous female *F8/F9* carriers as "asymptomatic"!** Up to ~30% of female carriers have clotting factor levels <40% (skewed X-inactivation) and risk **severe menorrhagia and postpartum hemorrhage**—always measure baseline Factor VIII/IX activity and avoid invasive forceps/vacuum delivery in an untested male fetus!

## 10.2. Thalassemias

### 1. Core Concepts
- **Mechanism / Principle:** **Autosomal recessive** hemoglobinopathies caused by reduced or absent synthesis of $\alpha$- or $\beta$-globin chains (the world's most common monogenic disorders, enriched across the Mediterranean, Middle East, South Asia, and **Southeast Asia** due to heterozygous *Plasmodium falciparum* malaria protection!):
  - **$\alpha$-Thalassemia (16p13.3 — FOUR functional genes: `αα/αα`, *HBA1* & *HBA2*):** **>85–90% caused by LARGE DELETIONS** (`-α3.7`, `-α4.2`, `--SEA`, `--MED`, `--FIL`—requiring **Gap-PCR / MLPA**, NOT standard short-read sequencing alone!) plus key non-deletional alleles (**Hb Constant Spring**!). Severity scales with deleted copies: **1 deleted (`-α/αα`)** = silent carrier; **2 deleted (`--/αα` cis [Southeast Asian `--SEA`!] vs. `-α/-α` trans)** = $\alpha$-thalassemia trait (**CRITICAL DISTINCTION:** `cis --SEA/αα` couples carry a **25% risk of lethal Hb Bart's Hydrops Fetalis [`--/--`, 4 deleted]**, whereas `trans -α/-α` couples cannot produce `--/--`!); **3 deleted (`--/-α`)** = **Hemoglobin H (HbH) Disease** (moderate hemolytic anemia, splenomegaly).
  - **$\beta$-Thalassemia (11p15.4 — TWO genes, *HBB*):** **>95% caused by POINT MUTATIONS / small indels** (splicing, promoter, nonsense—$\beta^0$ zero synthesis vs. $\beta^+$ reduced synthesis; plus **HbE** [`p.Glu26Lys`, activates cryptic splice site] extraordinarily common in Southeast Asia—**HbE/$\beta^0$-thalassemia** causes ~50% of severe transfusion-dependent thalassemia worldwide!).
- **Key Clinical or Technical Pearls:** **CURATIVE CRISPR GENE-EDITING BREAKTHROUGH (2023–2024):** **Exagamglogene autotemcel (Casgevy)**—autologous CRISPR-Cas9 editing of the erythroid-specific enhancer of ***BCL11A*** (reactivating fetal hemoglobin **HbF $\gamma$-globin** to replace defective $\beta$-globin!)—and **betibeglogene autotemcel (Zynteglo)** lentiviral gene addition are FDA/EMA-approved **one-time curative therapies** for transfusion-dependent $\beta$-thalassemia (and sickle cell disease)!

## 10.3. Hemochromatosis

### 1. Core Concepts
- **Mechanism / Principle:** **Hereditary Hemochromatosis (HH)** is an iron-overload disorder caused by **inappropriately low hepatic hepcidin production** $\rightarrow$ unchecked ferroportin-mediated duodenal iron absorption $\rightarrow$ parenchymal iron toxicity in **liver (cirrhosis / hepatocellular carcinoma!), pancreas ("bronze diabetes"), heart (dilated cardiomyopathy / arrhythmias), pituitary (hypogonadism), and joints (2nd–3rd MCP arthropathy)**.
- **Associated Genes / Markers / Algorithms (EASL 2022 Classification):**
  - ***HFE*-Related Hemochromatosis (OMIM #235200, AR — ~85–90% of European HH!):** **Homozygous `p.Cys282Tyr` (`C282Y/C282Y`)** (carrier frequency ~1:10 in Northern Europeans, yet **incomplete clinical penetrance**: ~20–30% of male homozygotes and ~1–10% of female homozygotes—protected by menstruation—develop clinical organ overload!). **CRITICAL RULE (EASL 2022):** **`C282Y/H63D` compound heterozygotes** and **`H63D/H63D` homozygotes** rarely cause severe primary iron overload alone (usually mild ferritin elevation amplified by alcohol/MASLD!).
  - **Non-*HFE* Hemochromatosis:** **Juvenile Hemochromatosis (<30 yr, severe cardiomyopathy & hypogonadism!)** caused by biallelic ***HJV* (hemojuvelin)** or ***HAMP* (hepcidin)**; ***TFR2*** (AR); and **Autosomal Dominant Ferroportin Disease (*SLC40A1* — macrophage iron retention vs. hepcidin-resistant parenchymal overload!)**.
- **Key Clinical or Technical Pearls:** Screen with **transferrin saturation (TSAT $\ge 45\%$)** + **serum ferritin** FIRST, then ***HFE* genotyping (`C282Y/H63D`)**; **therapeutic phlebotomy** initiated **BEFORE cirrhosis develops restores a 100% NORMAL LIFE EXPECTANCY**!

## 10.4. Porphyrias

### 1. Core Concepts
- **Mechanism / Principle:** **Porphyrias** are enzymatic defects across the **8-step heme biosynthesis pathway** dividing clinically into **Acute Hepatic Porphyrias (AHPs)** (neurovisceral attacks without skin blisters—except VP/HCP!) and **Cutaneous Porphyrias** (painful/blistering photosensitivity!).
- **Associated Genes / Markers / Algorithms:**
  - **Acute Intermittent Porphyria (AIP — *HMBS*, AD, ~10–20% low clinical penetrance!):** **Attacks triggered by CYP450-inducing drugs (sulfonamides, barbiturates, phenytoin, estrogens/progestins), fasting, alcohol, or stress** $\rightarrow$ hepatic *ALAS1* induction $\rightarrow$ toxic **$\delta$-aminolevulinic acid (ALA) & porphobilinogen (PBG)** accumulation $\rightarrow$ **severe unexplained abdominal pain, hyponatremia (SIADH), dark/port-wine urine, acute motor neuropathy/quadriparesis, psychosis!** **DIAGNOSIS:** **SPOT URINE PBG during an acute attack** (confirm by *HMBS* sequencing!). **PRECISION THERAPIES:** Acute **IV hemin** + IV dextrose; for recurrent attacks, FDA-approved **givosiran** (monthly subcutaneous ***ALAS1*-targeting siRNA** reducing attack rates by ~74%!).
  - **Variegate Porphyria (*PPOX*, AD) & Hereditary Coproporphyria (*CPOX*, AD):** Acute neurovisceral attacks **PLUS** blistering cutaneous photosensitivity!
  - **Cutaneous Porphyrias:** **Erythropoietic Protoporphyria (EPP — *FECH*, AR/pseudodominant: 1 severe *FECH* variant *in trans* with the common hypomorphic intronic splicing SNP `c.315-48T>C` [IVS3-48C]!)**—immediate painful non-blistering sunlight burning in childhood + hepatobiliary gallstones/liver failure (treat with **afamelanotide**!); **Porphyria Cutanea Tarda (PCT — *UROD*)** (mostly sporadic/iron/alcohol/HCV-triggered, blistering on dorsal hands).

## 10.5. Variable Primary Immunodeficiency

### 1. Core Concepts
- **Mechanism / Principle:** **Common Variable Immunodeficiency (CVID)** is the **most common symptomatic Primary Immunodeficiency / Inborn Error of Immunity (IEI)** (~1:25,000), defined by markedly reduced **IgG** plus low **IgA and/or IgM**, **poor vaccine antibody responses**, and exclusion of secondary causes—presenting with recurrent sinopulmonary infections (bronchiectasis), **autoimmune cytopenias (ITP/AIHA)**, granulomatous-lymphocytic interstitial lung disease (**GLILD**), enteropathy, and elevated **lymphoma** risk!
- **Associated Genes / Markers / Algorithms:** Historically considered purely polygenic/idiopathic, **WES/IEI NGS panels now identify an actionable MONOGENIC cause in ~20–35% of CVID patients!**
  - **Key Monogenic CVID / Immune-Dysregulation Genes:** ***NFKB1*** (**#1 monogenic CVID gene in Europeans**, AD haploinsufficiency!), ***NFKB2*** (AD — CVID + **central adrenal insufficiency/ACTH deficiency**!), ***TNFRSF13B* (TACI)** (susceptibility/risk modifier!), ***CTLA4*** & ***LRBA*** (severe autoimmunity/enteropathy/GLILD — **PRECISION RESCUE with abatacept [CTLA4-Ig]!!**), ***PIK3CD*** & ***PIK3R1*** (**Activated PI3K$\delta$ Syndrome [APDS]** — lymphoproliferation, EBV/CMV viremia, lymphoma — **FDA-approved PI3K$\delta$ inhibitor leniolisib!!**), ***STAT3* GoF** (ruxolitinib/tocilizumab!), ***ICOS***, and **X-linked Agammaglobulinemia mimic (*BTK*, absent CD19+ B cells!)**.
- **Key Clinical or Technical Pearls:** **Genetic testing in CVID is NO LONGER academic—it unlocks precision immunomodulators** (**leniolisib** for *PIK3CD/R1* APDS, **abatacept** for *CTLA4/LRBA*, **JAK inhibitors** for *STAT1/STAT3* GoF!) beyond standard IgG replacement therapy (IVIG/SCIG)!

| Disorder | Core Definitive Genes | Critical Diagnostic Assay / Blind Spot | Breakthrough Precision Therapy |
| :--- | :--- | :--- | :--- |
| **Hemophilia A / B** | ***F8*** (XL), ***F9*** (XL) | **IS-PCR for *F8* Intron 22 & 1 inversions FIRST** (WES misses ~45% severe HA!) | **Emicizumab**; **AAV gene therapy** (*F9* Padua Hemgenix / *F8* Roctavian) |
| **Thalassemias** | ***HBA1/HBA2*** ($\alpha$, CNV!), ***HBB*** ($\beta$, SNV + HbE) | **Gap-PCR / MLPA for $\alpha$-deletions** (`--SEA` *cis* hydrops risk!) + *HBB* sequencing | **CRISPR Casgevy (*BCL11A* editing)** & **Zynteglo** gene therapy; chelation |
| **Hemochromatosis** | ***HFE*** (`C282Y/C282Y`), ***HJV***, ***HAMP***, ***TFR2***, ***SLC40A1*** | **TSAT $\ge 45\%$ + Ferritin** FIRST $\rightarrow$ *HFE*; note `C282Y/H63D` rarely causes severe overload | **Therapeutic phlebotomy** (normal lifespan if started pre-cirrhosis!) |
| **Porphyrias** | ***HMBS*** (AIP), ***PPOX*** (VP), ***CPOX*** (HCP), ***FECH*** (EPP) | **Spot urine PBG during attack**; check **`IVS3-48C` *in trans*** in EPP (*FECH*)! | **IV Hemin** (acute) + ***ALAS1* siRNA Givosiran** (recurrent AHP); **afamelanotide** (EPP) |
| **CVID / IEI** | ***NFKB1/2***, ***CTLA4***, ***LRBA***, ***PIK3CD/R1*** (APDS), ***STAT3*** | Broad IEI NGS panel (~20–35% yield in CVID!) + B/T lymphocyte flow cytometry | **IVIG/SCIG** + **Leniolisib** (APDS), **Abatacept** (*CTLA4/LRBA*), **JAKi** (*STAT3*)! |

```mermaid
flowchart TD
    A["Hematologic, Iron, Porphyria, or Primary Immunodeficiency Referral"] --> B{"Clinical Presentation?"}
    B -- "Severe Hemophilia A (Factor VIII <1%)" --> C["Tier-1: F8 Intron 22 & 1 Inversion PCR (Catches ~45-50%) -> If Neg: F8 Sequencing + MLPA"]
    B -- "Microcytic Anemia (Normal Iron) / Preconception Screen" --> D["Hb Electrophoresis / HPLC + Alpha-Globin Gap-PCR/MLPA (Check cis --SEA!) + HBB Sequencing"]
    B -- "TSAT >=45% + High Ferritin" --> E["HFE Genotyping (C282Y/H63D) -> If Neg & Young/Severe: Non-HFE Panel (HJV, HAMP, TFR2, SLC40A1) -> Phlebotomy"]
    B -- "Recurrent Severe Abdominal Pain + Hyponatremia + Neuropathy" --> F["STAT Spot Urine PBG -> HMBS/PPOX/CPOX Sequencing -> IV Hemin & Givosiran (ALAS1 siRNA)"]
    B -- "CVID (Low IgG/IgA + Poor Vaccine Response + Autoimmunity/GLILD)" --> G["IEI NGS Panel (NFKB1/2, CTLA4, LRBA, PIK3CD/R1, STAT3) -> Targeted Abatacept / Leniolisib / IVIG"]
```

!!! tip "Clinical Pearl — Distinguish *Cis* (`--SEA/αα`) vs. *Trans* (`-α/-α`) Two-Gene $\alpha$-Thalassemia Trait!"
    Both genotypes show identical mild microcytic hypochromic CBC indices, yet their reproductive risk is vastly different: two **`cis` (`--SEA/αα`)** carrier parents face a **25% risk of fatal Hb Bart's Hydrops Fetalis (`--/--`)** (and severe maternal preeclampsia/mirror syndrome!), whereas **`trans` (`-α/-α`)** carriers can NEVER produce a `--/--` fetus! Always confirm exact deletion configuration by Gap-PCR/MLPA!

!!! info "Vietnamese Clinical Evidence — Author's Research Spotlight"
    In Vietnam and Southeast Asia, thalassemia carrier screening must simultaneously capture **large α-globin deletions** (`--SEA`, `-α3.7`, `-α4.2`) and **sequence-level variants** across *HBB* (including HbE and $\beta^0/\beta^+$ point mutations) and *HBA1/HBA2* (such as non-deletional Hb Constant Spring). Grounded in **Dr. Thanh-Thanh Thi Nguyen's** MSc Internal Medicine–Hematology research domain, this Vietnamese cohort study demonstrated that **combining Gap-PCR with targeted next-generation sequencing (NGS)** significantly improves $\alpha$- and $\beta$-thalassemia carrier detection in pregnant women—overcoming the inherent blind spots of single-modality hematologic or molecular assays to strengthen prenatal prevention of severe Hb Bart's hydrops fetalis and transfusion-dependent $\beta$-thalassemia.

    - **Citation:** Lam TT, Nguyen DT, Le QT, Thanh-Thanh Thi Nguyen, et al. *Combined gap-polymerase chain reaction and targeted next-generation sequencing improve α- and β-thalassemia carrier screening in pregnant women in Vietnam.* *Hemoglobin*. 2022;46(4):233–239. [DOI: 10.1080/03630269.2022.2096461](https://doi.org/10.1080/03630269.2022.2096461)

### 3. Case Study & Clinical Reasoning
> **Clinical Vignette:** A 24-year-old woman presents to the emergency room for the fourth time in 8 months with excruciating diffuse abdominal pain (benign abdominal exam and normal CT scan), tachycardia, serum sodium of 124 mmol/L, and new symmetric proximal arm weakness triggered 4 days after starting trimethoprim-sulfamethoxazole for a urinary tract infection. A random urine sample left on the counter turns dark reddish-brown; **spot urine porphobilinogen (PBG)** returns 25× normal. Genetic testing identifies a heterozygous pathogenic variant in ***HMBS*** (`p.Arg173Trp`).
>
> **Diagnostic & Management Reasoning:** This confirms **Acute Intermittent Porphyria (AIP, OMIM #176000)** precipitated by a porphyrinogenic sulfonamide antibiotic! Acute life-saving treatment requires: (1) **immediate discontinuation of sulfonamides** (consult `porphyriadrugs.com` for safe drugs!); (2) **IV hemin (heme arginate/panhematin)** (directly represses hepatic *ALAS1*!) plus IV 10% dextrose and careful correction of SIADH hyponatremia; (3) because she suffers $\ge 4$ severe attacks per year, initiate monthly subcutaneous **givosiran (*ALAS1* siRNA)** to prevent future paralytic attacks; and (4) **cascade *HMBS* testing** of first-degree relatives so latent carriers receive lifelong porphyrinogenic drug-avoidance alerts!
>
> **Case Study Evidence & Citations:** Illustrative metabolic-hematology vignette modeled on severe recurrent Acute Intermittent Porphyria (*HMBS*, [OMIM #176000](https://omim.org/entry/176000)) triggered by porphyrinogenic sulfonamides and prevented by *ALAS1*-targeted siRNA therapy. Supporting evidence: Balwani M et al., Phase 3 trial of RNAi therapeutic givosiran for acute intermittent porphyria (ENVISION, *N Engl J Med* 2020; [PMID: 32521132](https://pubmed.ncbi.nlm.nih.gov/32521132/)); *GeneReviews*: Acute Intermittent Porphyria ([NBK1116](https://www.ncbi.nlm.nih.gov/books/NBK1116/)).

---

## Self-Assessment & Quick Review

??? question "Question 1: A newborn boy with severe Hemophilia A (Factor VIII <1%) undergoes targeted short-read NGS of all 26 exons of *F8*, which returns completely negative. What mutation was missed and what assay confirms it?"
    **Answer:** A **homologous recombination inversion of *F8* intron 22 (~40–45% of severe HA) or intron 1 (~2–5%)**, which splits *F8* cleanly within an intron without changing coding exon sequences—making it completely invisible to standard exon-based NGS! Confirm immediately with **Inverse Shifting-PCR (IS-PCR) or Long-Range PCR** (or Long-Read sequencing)!

??? question "Question 2: A 19-year-old woman with CVID, massive lymphadenopathy, persistent EBV viremia, and recurrent bronchiectasis undergoes an Inborn Errors of Immunity NGS panel and is found to carry a heterozygous gain-of-function variant in *PIK3CD* (`p.Glu1021Lys`). What syndrome does she have and what targeted oral FDA-approved medication directly corrects her immune pathway?"
    **Answer:** **Activated PI3K$\delta$ Syndrome Type 1 (APDS1).** Constitutive PI3K$\delta$ signaling drives B/T-cell senescence, hypogammaglobulinemia, lymphoproliferation, and lymphoma risk. She qualifies directly for **leniolisib**, an FDA-approved selective oral **PI3K$\delta$ inhibitor** that shrinks lymphadenopathy/splenomegaly and normalizes B-cell maturation!


---

## References & Further Reading

1. Srivastava A, Santagostino E, Dougall A, et al. WFH Guidelines for the management of hemophilia, 3rd edition. *Haemophilia*. 2020;26(Suppl 6):1–158. [PMID: 32744769](https://pubmed.ncbi.nlm.nih.gov/32744769/)
2. Locatelli F, Lang P, Wall D, et al. (CLIMB THAL-111 Study Group). Exagamglogene autotemcel for transfusion-dependent $\beta$-thalassemia. *N Engl J Med*. 2024;390(18):1663–1676. [PMID: 38657790](https://pubmed.ncbi.nlm.nih.gov/38657790/)
3. European Association for the Study of the Liver (EASL). EASL Clinical Practice Guidelines on haemochromatosis. *J Hepatol*. 2022;77(2):479–502. [PMID: 35662478](https://pubmed.ncbi.nlm.nih.gov/35662478/)
4. Balwani M, Sardh E, Ventura P, et al. Phase 3 trial of RNAi therapeutic givosiran for acute intermittent porphyria (ENVISION). *N Engl J Med*. 2020;382(24):2289–2301. [PMID: 32521132](https://pubmed.ncbi.nlm.nih.gov/32521132/)
5. Tangye SG, Al-Herz W, Bousfiha A, et al. Human inborn errors of immunity: 2024 update on the classification from the IUIS Expert Committee. *J Clin Immunol*. 2024;45(1):1–45. [PMID: 39912863](https://pubmed.ncbi.nlm.nih.gov/39912863/)
6. OMIM Entries #306700 (Hemophilia A *F8*), #235200 (Hemochromatosis *HFE*), #176000 (AIP *HMBS*): [omim.org/entry/176000](https://omim.org/entry/176000)
7. Lam TT, Nguyen DT, Le QT, Thanh-Thanh Thi Nguyen, et al. Combined gap-polymerase chain reaction and targeted next-generation sequencing improve α- and β-thalassemia carrier screening in pregnant women in Vietnam. *Hemoglobin*. 2022;46(4):233–239. [DOI: 10.1080/03630269.2022.2096461](https://doi.org/10.1080/03630269.2022.2096461)
