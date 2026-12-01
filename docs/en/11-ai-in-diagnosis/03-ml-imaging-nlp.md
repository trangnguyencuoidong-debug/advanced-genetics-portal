# 11.5–11.7.4 Pattern Recognition/ML, Medical Imaging & Clinical NLP

!!! abstract "Study Status"
    - **Status:** [ ] Not Started | [ ] In Progress | [ ] Completed
    - **Primary References:** Rajpurkar P, Chen E, Banerjee O, Topol EJ. **AI in Health and Medicine** (*Nat Med* 2022); Esteva A et al. Deep Learning–Enabled Medical Computer Vision (*NPJ Digit Med* 2021); Campanella G et al. Clinical-Grade Computational Pathology (*Nat Med* 2019) & PathAI NASH/Oncology Validation; Lång K et al. **MASAI Randomized Trial of AI-Supported Mammography Screening** (*Lancet Oncol* 2023); Singhal K et al. **Large Language Models Encode Clinical Knowledge** (*Nature* 2023); NeurIPS / *NEJM AI* Clinical NLP Benchmarks.

## 11.5. Pattern Recognition and Machine Learning in Clinical Diagnostics

### 1. Core Concepts
- **11.5.1. Machine Learning Techniques for Pattern Recognition in Clinical Data:** Clinical pattern recognition spans four core algorithmic families: (1) **Supervised Learning** (regularized regression, Support Vector Machines, Random Forests, Gradient Boosted Decision Trees [**XGBoost/LightGBM/CatBoost** — still state-of-the-art on tabular clinical labs!], and Deep Neural Networks); (2) **Unsupervised Learning** (k-means, hierarchical clustering, PCA/UMAP, autoencoders discovering novel disease endotypes); (3) **Self-Supervised & Foundation Pretraining** (contrastive learning / masked modeling on millions of unlabeled slides, scans, or notes, reducing labeled data needs by 10×!); and (4) **Multiple Instance Learning (MIL)** (essential for gigapixel digital pathology slides where only slide-level labels exist!).
- **11.5.2. Early Disease Detection Through Pattern Analysis (PathAI):** Computational pathology platforms such as **PathAI** (and foundation pathology models like UNI/Prov-GigaPath/Paige Prostate [FDA De Novo]) analyze digitized **Whole-Slide Images (WSIs)** at cellular resolution using CNNs/ViTs + MIL to: (1) reduce pathologist inter-observer variability in **MASH/NASH liver fibrosis scoring** (AI-assisted digital pathology [AIM-MASH] qualified as an FDA Drug Development Tool!), **PD-L1/HER2-low quantitative IHC scoring**, and **tumor-infiltrating lymphocyte (TIL)** quantification; and (2) predict **occult molecular genetics directly from routine H&E slides** (e.g., **MSI-H/dMMR screening in colorectal cancer**, *BRAF/EGFR* status, and breast cancer recurrence risk!).
- **11.5.3. Development of Predictive Models for Accurate Diagnoses:** High-integrity diagnostic modeling requires: clinically meaningful cohort inclusion, **temporal + external geographic validation** (testing on future years and independent hospitals!), **discrimination** (AUROC, AUPRC), **calibration** (Brier score, calibration-in-the-large, calibration slope $\approx 1.0$), and **Clinical Utility** evaluated via **Decision Curve Analysis (DCA — Net Benefit across clinically actionable risk thresholds!)**.
- **11.5.4. Implementation of ML Algorithms in Health Data Interpretation:** Translate validated models into routine clinical workflow via **FHIR-integrated inference microservices**, calibrated risk categories (Low/Intermediate/High aligned to clinical actions), and **interpretable explanations** (SHAP feature attributions) while training clinicians to avoid **automation bias** (over-trusting wrong AI predictions) and **algorithm aversion** (ignoring accurate AI alerts!).

## 11.6. Interpretation of Medical Images Using AI

### 1. Core Concepts
- **11.6.1. AI Systems for Anomaly Detection and Classification in Medical Images:** Computer vision performs four distinct clinical imaging tasks: (1) **Triage / Classification** (flagging critical **intracranial hemorrhage, large-vessel occlusion [LVO] stroke, pulmonary embolism, pneumothorax** to the top of the radiologist worklist—e.g., Viz.ai, Aidoc, dramatically cutting stroke door-to-thrombectomy times!); (2) **Object Detection** (bounding boxes for pulmonary nodules on LDCT or colonic polyps on endoscopy); (3) **Semantic/Instance Segmentation** (pixel/voxel-level organ/tumor volumetry via **U-Net / nnU-Net**, e.g., automated Total Kidney Volume [TKV] in ADPKD or cardiac CMR chamber/LGE quantification!); and (4) **Image Reconstruction & Denoising** (low-dose CT and accelerated MRI reconstruction!).
- **11.6.2. Deep Learning in X-rays, MRIs, and CT Scans:**
  - **Chest X-rays & Mammography:** DenseNet/ViT models match specialist accuracy for pneumothorax/TB/effusion; landmark **MASAI Randomized Controlled Trial (*Lancet Oncol* 2023, >80,000 women)** proved AI-supported mammography screening **increased breast cancer detection by ~20% while cutting radiologist screen-reading workload by 44%** with no increase in false positives!
  - **CT Scans:** 3D CNNs excel in acute neurovascular triage (ICH/LVO), coronary calcium scoring, pulmonary nodule Lung-RADS tracking, and opportunistic bone-density/sarcopenia screening from routine abdominal CTs!
  - **MRI:** Automated brain tumor segmentation, prostate **PI-RADS** lesion detection, cardiac MRI (CMR) chamber/myocardial strain/fibrosis mapping, and fetal/pediatric brain white-matter maturation scoring!
- **11.6.3. AI Tools to Improve Diagnostic Imaging Accuracy and Speed:** Beyond standalone sensitivity, **AI-assisted double-reading** catches subtle "satisfaction-of-search" misses (second fractures, small apical pneumothoraces, subtle breast microcalcifications) and automates tedious linear/volumetric measurements (RECIST tumor response, Cobb scoliosis angle, bone age!).
- **11.6.4. Implementation of AI for Image-Based Clinical Decision-Making:** **CRITICAL SAFETY TRAP — Shortcut Learning (Clever Hans Effect):** Radiology CNNs can achieve high internal accuracy by reading **spurious confounders** instead of pathology—such as **portable ICU X-ray markers ("PORTABLE" text), chest-tube pixels, or hospital-specific scanner tags**! Mandatory mitigation requires **Grad-CAM/saliency sanity checks**, **multi-vendor/multi-hospital external testing**, and **silent prospective shadow validation** prior to live PACS deployment!

## 11.7. Natural Language Processing of Medical Records for Clinical Diagnosis

### 1. Core Concepts
- **11.7.1. Using NLP to Extract Relevant Information from Medical Records:** Roughly **~80% of rich clinical diagnostic information** (symptom onset, dysmorphic signs, family pedigree details, pathology histology, adverse drug reactions) is locked inside **unstructured free-text clinical notes**! Modern **Clinical NLP** evolved from rule-based regex/cTAKES $\rightarrow$ domain-pretrained Transformer encoders (**BioBERT, ClinicalBERT, PubMedBERT, GatorTron**) $\rightarrow$ **Large Language Models (LLMs)** performing zero/few-shot **Named Entity Recognition (NER)**, **Assertion/Negation Detection** (crucially distinguishing *"denies chest pain"*, *"family history of breast cancer"*, and *"rule out Marfan syndrome"* from active confirmed findings!!), **Temporal Relation Extraction**, and **Entity Linking** to **SNOMED-CT / UMLS / HPO**!
- **11.7.2. AI Systems for Analyzing Doctors' Notes and Patient Reports:** Clinical NLP pipelines parse longitudinal multi-specialty progress notes, discharge summaries, radiology reports, and genetic test PDFs—surfacing missed follow-up recommendations (e.g., incidental pulmonary nodules or positive Lynch IHC results never referred to genetics!), automating clinical trial eligibility screening, and accelerating **rapid NICU genomics phenotyping** (e.g., automated EHR-to-HPO extraction reducing phenotyping time from 60 minutes to <2 minutes!).
- **11.7.3. AI Tools for Summarizing and Classifying Medical Records:** Ambient clinical documentation (AI medical scribes like Nuance DAX / Abridge) and LLM-powered EHR summarizers synthesize multi-year charts into structured problem-oriented handoffs and patient-friendly after-visit summaries—requiring strict auditing for **omission errors** (dropping a critical allergy or genetic risk!) and **extrinsic hallucinations** (inventing unrecorded labs or exams!).
- **11.7.4. NLP Identification of Symptoms and Diagnoses from Clinical Texts:** In clinical genetics, specialized NLP engines (**ClinPhen, Doc2HPO, PhenoBERT, LLM-HPO extractors**) convert messy pediatric/adult clinic narratives directly into ranked **Human Phenotype Ontology (HPO)** profiles fed into genomic prioritization tools (**Exomiser / LIRICAL**), dramatically accelerating rare-disease diagnostic yield across hospital EHRs!

| AI Diagnostic Domain | Core Model Architecture | Flagship Clinical Applications | Critical Pitfall & Mandatory Mitigation |
| :--- | :--- | :--- | :--- |
| **Tabular & Pathology ML** | XGBoost/LightGBM; **ViT + MIL** (PathAI, Paige) | Sepsis/AKI triage; **MASH fibrosis, PD-L1/HER2, H&E $\rightarrow$ MSI-H prediction** | Stain/scanner variability $\rightarrow$ stain normalization & multi-lab validation |
| **Medical Imaging DL** | **2D/3D CNN (ResNet/DenseNet), U-Net/nnU-Net, ViT** | **Stroke LVO / ICH triage (Viz.ai/Aidoc)**, **MASAI mammography**, CMR/TKV volumetry | **Shortcut learning** (portable tags/chest tubes) $\rightarrow$ **Grad-CAM + external multi-vendor testing!** |
| **Clinical NLP & LLMs** | **ClinicalBERT / PubMedBERT, Clinical LLMs + RAG** | **Negation/family-hx NER**, **EHR $\rightarrow$ HPO rare-disease phenotyping (ClinPhen/Doc2HPO)**, ambient summarization | **Negation errors & hallucinations** $\rightarrow$ assertion classifiers + **source-linked human verification!** |

```mermaid
flowchart TD
    A["Unstructured Clinical Inputs (WSI Pathology + PACS X-Ray/CT/MRI + Free-Text EHR Notes)"] --> B["Pathology MIL / ViT (PathAI: Fibrosis, Biomarkers, H&E->MSI)"]
    A --> C["Radiology 3D CNN / U-Net (ICH/LVO Triage, Mammography, Volumetry)"]
    A --> D["Clinical NLP / LLM (NER + Negation/Family-Hx Assertion -> HPO / SNOMED)"]
    B --> E["Explainability & Sanity Audit (Attention Heatmaps, Grad-CAM, Source Citations)"]
    C --> E
    D --> E
    E --> F["Clinical Utility Check (Calibration, DCA Net Benefit & Clinician Action)"]
```

!!! tip "Clinical Pearl — Watch Out for Shortcut Learning in Medical Imaging AND Negation Errors in Clinical NLP!"
    Two silent failure modes to audit in every diagnostic AI review: (1) **Imaging Shortcut Learning** (CNN classifying ICU severity from the `"PORTABLE"` X-ray stamp rather than lung parenchyma); and (2) **NLP Negation/Experiencer Errors** (confusing *"mother had BRCA1 breast cancer"* or *"no evidence of Marfan"* with an active diagnosis in the patient!).

### 3. Case Study & Clinical Reasoning
> **Clinical Vignette:** A large academic health system deploys an integrated **Clinical NLP + Digital Pathology** quality-safety pipeline to prevent missed **Lynch Syndrome** diagnoses. First, an H&E digital-pathology MIL model screens newly resected colorectal adenocarcinomas for predicted **MSI-H/dMMR morphology**; second, a Clinical NLP assertion engine continuously scans pathology reports and oncology notes across 8 hospitals to verify that every dMMR/MSI-H patient (*BRAF*-WT / unmethylated) receives a completed clinical genetics referral. Within 6 months, the pipeline flags **14 missed dMMR colorectal and endometrial cancer patients** whose abnormal IHC reports were buried in scanned PDFs without genetics follow-up—resulting in **5 newly confirmed Lynch Syndrome families** and timely cascade screening of 19 at-risk relatives!
>
> **Diagnostic & Management Reasoning:** Rather than trying to "replace" pathologists or geneticists, pairing **computational pathology pattern recognition** with **EHR clinical NLP safety-net tracking** solves one of real-world oncology's biggest care gaps (historically ~40–60% of eligible dMMR cancer patients never complete germline Lynch testing!), demonstrating high clinical **Net Benefit** with minimal alert fatigue!
>
> **Case Study Evidence & Citations:** *Illustrative health-system implementation vignette modeled on computational pathology MSI-H/dMMR histology prediction paired with automated EHR clinical NLP referral tracking for Lynch syndrome.* Supporting evidence: Kather JN et al., Deep learning can predict microsatellite instability directly from histology in gastrointestinal cancer (*Nat Med* 2019; [PMID: 31160815](https://pubmed.ncbi.nlm.nih.gov/31160815/)); Campanella G et al., Clinical-grade computational pathology using weakly supervised deep learning (*Nat Med* 2019; [PMID: 31308507](https://pubmed.ncbi.nlm.nih.gov/31308507/)); Rajpurkar P et al., AI in health and medicine (*Nat Med* 2022; [PMID: 35058619](https://pubmed.ncbi.nlm.nih.gov/35058619/)).

---

## Self-Assessment & Quick Review

??? question "Question 1: What did the landmark MASAI randomized controlled trial (*Lancet Oncology*, 2023) demonstrate regarding AI-supported breast cancer mammography screening?"
    **Answer:** Across >80,000 screened women, **AI-supported mammography triage** (using AI to route low-risk exams to single-reading and high-risk exams to double-reading with AI detection overlays) **increased breast cancer detection rates by ~20%** (predominantly invasive and small early-stage cancers) with **NO increase in false-positive recall rates**, while reducing radiologist screen-reading workload by **44%**!

??? question "Question 2: Why is 'Experiencer and Negation Assertion Detection' essential before feeding NLP-extracted symptoms from clinical notes into a rare-disease genomic prioritizer like Exomiser?"
    **Answer:** Clinical genetics notes routinely list ruled-out differentials (*"no ectopia lentis, rule out Marfan"*) and family phenotypes (*"father has aortic aneurysm and deafness"*). A naive keyword/NER extractor without **negation and experiencer assertion modeling** injects false-positive HPO terms into **Exomiser**, severely degrading causal-gene ranking accuracy!


---

## References & Further Reading

1. Rajpurkar P, Chen E, Banerjee O, Topol EJ. AI in health and medicine. *Nat Med*. 2022;28(1):31–38. [PMID: 35058619](https://pubmed.ncbi.nlm.nih.gov/35058619/)
2. Esteva A, Chou K, Yeung S, et al. Deep learning-enabled medical computer vision. *NPJ Digit Med*. 2021;4(1):5. [PMID: 33420381](https://pubmed.ncbi.nlm.nih.gov/33420381/)
3. Campanella G, Hanna MG, Geneslaw L, et al. Clinical-grade computational pathology using weakly supervised deep learning on whole slide images. *Nat Med*. 2019;25(8):1301–1309. [PMID: 31308507](https://pubmed.ncbi.nlm.nih.gov/31308507/)
4. Kather JN, Pearson AT, Halama N, et al. Deep learning can predict microsatellite instability directly from histology in gastrointestinal cancer. *Nat Med*. 2019;25(7):1054–1056. [PMID: 31160815](https://pubmed.ncbi.nlm.nih.gov/31160815/)
5. Lång K, Josefsson V, Larsson AM, et al. Artificial intelligence-supported screen reading versus standard double reading in the Mammography Screening with Artificial Intelligence trial (MASAI): a clinical safety analysis. *Lancet Oncol*. 2023;24(8):936–944. [PMID: 37541274](https://pubmed.ncbi.nlm.nih.gov/37541274/)
6. Singhal K, Azizi S, Tu T, et al. Large language models encode clinical knowledge. *Nature*. 2023;620(7972):172–180. [PMID: 37438534](https://pubmed.ncbi.nlm.nih.gov/37438534/)
