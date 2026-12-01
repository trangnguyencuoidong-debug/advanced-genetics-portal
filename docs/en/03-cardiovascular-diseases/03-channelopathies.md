# 3.6–3.9 Channelopathies & Arrhythmias

!!! abstract "Study Status"
    - **Status:** [ ] Not Started | [ ] In Progress | [ ] Completed
    - **Primary References:** Zeppenfeld K, Tfelt-Hansen J et al. **2022 ESC Guidelines for the Management of Patients with Ventricular Arrhythmias and the Prevention of Sudden Cardiac Death** (*Eur Heart J* 2022); Wilde AAM et al. **EHRA/HRS/APHRS/LAHRS Expert Consensus Statement on Genetic Testing for Cardiac Diseases** (*Europace* 2022); Schwartz PJ et al. LQTS Schwartz Diagnostic Criteria; ClinGen Arrhythmia Gene-Disease Validity Curations.

## 3.6. Long QT Syndrome

### 1. Core Concepts
- **Mechanism / Principle:** **Congenital Long QT Syndrome (LQTS)** is an inherited cardiac ion-channelopathy (prevalence ~1:2,000) characterized by delayed ventricular repolarization (prolonged corrected QT interval: **QTc $\ge 480$ ms**, or $\ge 460$ ms with syncope, or Schwartz score $\ge 3.5$), predisposing to **torsades de pointes (TdP)** polymorphic ventricular tachycardia, syncope, and sudden cardiac death (SCD) in structurally normal hearts.
- **Associated Genes / Markers / Algorithms:** ClinGen recognizes **3 major definitive LQTS genes** accounting for ~75–80% of all cases (plus minor syndromic genes *CALM1/2/3*, *TRDN*, *CACNA1C* [Timothy syndrome], *KCNJ2* [Andersen-Tawil]):
  - **LQT1 (*KCNQ1*, ~35–40%, LoF $I_{Ks}$ potassium channel):** Broad-based T-wave; events triggered by **physical exercise & especially SWIMMING**! **Best response to non-selective $\beta$-blockers (nadolol/propranolol)**. Biallelic *KCNQ1* or *KCNE1* causes **Jervell and Lange-Nielsen syndrome** (severe LQTS + congenital sensorineural deafness!).
  - **LQT2 (*KCNH2 / hERG*, ~30%, LoF $I_{Kr}$ potassium channel):** Bifid/notched low-amplitude T-wave; events triggered by **sudden auditory startle (alarm clocks, telephone ringing)** and **postpartum period**! Sensitive to hypokalemia.
  - **LQT3 (*SCN5A*, ~5–10%, Gain-of-Function late $I_{Na}$ sodium current):** Long flat ST segment with late-onset peaked T-wave; events occur predominantly during **sleep / rest**! Responsive to sodium channel blocker **mexiletine** (which directly shortens QTc in LQT3!) in addition to nadolol.
- **Key Clinical or Technical Pearls:** **Genotype directly dictates drug choice!** **Nadolol** (or propranolol) is the gold-standard $\beta$-blocker (metoprolol is inferior and discouraged in LQT1/2!); **mexiletine** is added in LQT3 (and selected LQT2); **strict avoidance of QT-prolonging drugs** (`CredibleMeds.org`) and aggressive K⁺/Mg²⁺ repletion are universal Class I mandates. Notably, ~25–35% of genotype-positive LQTS carriers have a **"concealed" normal resting QTc (<440–460 ms)** yet still carry SCD risk and require $\beta$-blocker protection and drug avoidance!

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** QTc $\ge 480$ ms, Schwartz score $\ge 3.5$, unexplained exertional/startle syncope, aborted cardiac arrest, or family history of LQTS/SCD.
- **Workflow / Result Interpretation:** Perform resting + exercise recovery ECG (QTc at 4-min recovery detects concealed LQT1!), targeted LQTS genetic panel, genotype-specific therapy, and cascade testing of all first-degree relatives.

## 3.7. Brugada Syndrome

### 1. Core Concepts
- **Mechanism / Principle:** **Brugada Syndrome (BrS, OMIM #601144)** is an inherited arrhythmia syndrome (prevalence ~1:2,000 in Europe, up to **1:500–1:1,000 in Southeast Asia**, 8–10× higher symptomatic penetrance in adult males!) defined by a **Type 1 coved ST-segment elevation $\ge 2$ mm in $\ge 1$ right precordial lead (V1–V2)** positioned in the 2nd, 3rd, or 4th intercostal space—either spontaneous or provoked by a sodium-channel blocker (ajmaline, flecainide, procainamide)—predisposing to nocturnal agonal respiration and polymorphic VT/VF during **sleep or febrile illness**.
- **Associated Genes / Markers / Algorithms:** ClinGen re-evaluation famously established that ***SCN5A*** (Loss-of-Function $I_{Na}$ variants, identified in **~20% of BrS probands**) is the **ONLY definitive monogenic BrS gene**! Over 20 previously published "minor BrS genes" (*CACNA1C*, *SCN1B*, *GPD1L*, etc.) were downgraded to **Disputed** validity, and modern GWAS demonstrates that BrS is predominantly an **oligogenic/polygenic trait** where common regulatory variants (*SCN5A/SCN10A*, *HEY2*) powerfully modulate penetrance!
- **Key Clinical or Technical Pearls:**
  - **Spontaneous Type 1 ECG** carries substantially higher arrhythmic risk than drug-induced Type 1 ECG; **fever is a lethal trigger** (mutant Nav1.5 channels inactivate faster at elevated temperatures $\rightarrow$ **treat every fever aggressively with antipyretics!**).
  - Strictly avoid sodium-channel blockers and Brugada-triggering drugs (`BrugadaDrugs.org`); **quinidine** (blocks $I_{to}$) is effective for electrical storms or patients refusing/unsuitable for ICD; **ICD** is Class I for aborted cardiac arrest or documented spontaneous sustained VT.

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Spontaneous or drug-induced Type 1 Brugada ECG pattern (perform high right precordial leads V1/V2 at 2nd–3rd ICS!), unexplained nocturnal cardiac arrest, or family history of BrS/SUD.
- **Workflow / Result Interpretation:** Test ***SCN5A*** only (per ClinGen/ESC 2022) to avoid VUS noise from disputed genes; remember that a negative *SCN5A* result does **NOT** exclude BrS (~80% are *SCN5A*-negative, and *SCN5A*-negative relatives of an *SCN5A*-positive proband can still harbor polygenic BrS risk—so ECG screening during fever/follow-up remains prudent!).

## 3.8. Catecholaminergic Polymorphic Ventricular Tachycardia

### 1. Core Concepts
- **Mechanism / Principle:** **CPVT** (prevalence ~1:10,000) is a highly lethal, exercise- and emotion-induced adrenergic arrhythmia presenting in children/adolescents with a **completely normal resting 12-lead ECG and structurally normal heart**. Adrenergic surges trigger diastolic calcium ($\text{Ca}^{2+}$) leak from the sarcoplasmic reticulum via defective ryanodine receptors, generating delayed afterdepolarizations (DADs) and hallmark **bidirectional or polymorphic ventricular tachycardia** during exercise stress testing (typically starting at heart rates 110–130 bpm).
- **Associated Genes / Markers / Algorithms:**
  - **CPVT1 (Autosomal Dominant, ~60–65%):** ***RYR2*** gain-of-function missense variants (clustered in 4 mutational hotspots; high *de novo* rate).
  - **CPVT2 (Autosomal Recessive, ~2–5%):** ***CASQ2*** (calsequestrin-2, SR calcium buffer).
  - **Rare definitive CPVT genes:** *CALM1/2/3* (calmodulin), *TRDN* (triadin, AR), *TECRL* (AR).
- **Key Clinical or Technical Pearls:** **CPVT is frequently misdiagnosed as childhood "epilepsy" (convulsive syncope) or benign vasovagal syncope** because resting ECG and echocardiography are totally normal! **ICD shocks in CPVT can be FATAL** (pain/fear triggers an adrenergic catecholamine surge $\rightarrow$ electrical storm!): therefore, cornerstone therapy is **high-dose non-selective $\beta$-blocker (nadolol) + flecainide** (which directly blocks RyR2/Nav1.5-mediated $\text{Ca}^{2+}$ waves!) + **left cardiac sympathetic denervation (LCSD)** if refractory!

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Exertional or emotional syncope, exercise-induced PVCs progressing to bigeminy/bidirectional VT, or unexplained pediatric drowning/sudden death (molecular autopsy!).
- **Workflow / Result Interpretation:** Exercise stress test (diagnostic cornerstone) + targeted CPVT genetic panel (*RYR2*, *CASQ2*, *CALM1–3*, *TRDN*, *TECRL*) + universal nadolol therapy for all genotype-positive carriers (even asymptomatic!) + restriction of competitive sports.

## 3.8.1. Idiopathic Ventricular Fibrillation

### 1. Core Concepts
- **Mechanism / Principle:** **Idiopathic Ventricular Fibrillation (IVF)** is a diagnosis of exclusion applied to survivors of sudden cardiac arrest (VF) with no identifiable structural heart disease (normal coronary angiography, echo, CMR), no channelopathy phenotype (normal baseline/exercise/ajmaline ECGs), and no toxic/metabolic trigger.
- **Associated Genes / Markers / Algorithms:** Up to 10–20% of apparent IVF cases harbor occult genetic etiologies revealed by **broad arrhythmia + cardiomyopathy sequencing** ("concealed cardiomyopathy" in *FLNC*, *LMNA*, *PKP2*, *DSP*, *MYBPC3*; concealed *RYR2*/*SCN5A*/*CALM1–3*; and the Dutch founder ***DPP6*** risk haplotype causing short-coupled Purkinje-triggered VF!).
- **Key Clinical or Technical Pearls:** **ESC 2022 Guidelines emphasize comprehensive phenotyping** (including high-lead ECG, ajmaline challenge, exercise test, CMR with LGE) **and targeted channelopathy/cardiomyopathy testing**—avoiding indiscriminate massive panels in phenotypically negative relatives—plus **molecular autopsy** in Sudden Arrhythmic Death Syndrome (SADS) victims!

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** Aborted unexplained VF arrest or unexplained SADS death under age 40–50.
- **Workflow / Result Interpretation:** Secondary prevention **ICD** is mandatory (Class I); quinidine or Purkinje PVC ablation for recurrent short-coupled VF storms; longitudinal re-evaluation of the survivor and first-degree relatives because structural or ECG phenotypes can emerge years later!

## 3.9. Short QT Syndrome

### 1. Core Concepts
- **Mechanism / Principle:** **Short QT Syndrome (SQTS)** is an ultra-rare, highly lethal autosomal dominant channelopathy defined by **accelerated ventricular repolarization** (**QTc $\le 340$ ms**, or $\le 360$ ms with pathogenic variant, family history of SQTS/SCD $<40$ yr, or survived VT/VF) paired with tall, peaked, symmetric T-waves and very short atrial/ventricular effective refractory periods, predisposing to **paroxysmal atrial fibrillation in young patients** and sudden VF arrest.
- **Associated Genes / Markers / Algorithms:** Gain-of-function variants in cardiac potassium channels (**SQT1: *KCNH2*** [most common!]; **SQT2: *KCNQ1***; **SQT3: *KCNJ2***) or loss-of-function in *SLC4A3* (anion exchanger, intracellular alkalinization).
- **Key Clinical or Technical Pearls:** **Quinidine** (specifically hydroquinidine) is uniquely effective in **SQT1 (*KCNH2*)**—prolonging the QTc interval and preventing VF—whereas other Class III antiarrhythmics (sotalol, ibutilide) fail because the mutant hERG channel loses drug-binding affinity!

### 2. Clinical Application & Diagnostic / Implementation Workflow
- **Indications / When to Apply:** QTc $\le 340\text{–}360$ ms, unexplained lone atrial fibrillation in a child/young adult, or unexplained juvenile cardiac arrest.
- **Workflow / Result Interpretation:** Measure QTc at resting heart rate <80 bpm (Bazett over-corrects at tachycardia); test *KCNH2*, *KCNQ1*, *KCNJ2*, *SLC4A3*; consider ICD for survivors and quinidine for SQT1 or asymptomatic high-risk patients.

| Channelopathy | Definitive Genes (ClinGen) | Diagnostic ECG / Trigger Hallmark | First-Line Precision Therapy | Key Clinical Pitfall |
| :--- | :--- | :--- | :--- | :--- |
| **LQTS** | *KCNQ1* (LQT1), *KCNH2* (LQT2), *SCN5A* (LQT3) | QTc $\ge 480$ ms; LQT1 **swimming/exercise**; LQT2 **startle/postpartum**; LQT3 **sleep** | **Nadolol** (all) + **Mexiletine** (LQT3); avoid `CredibleMeds.org` drugs | ~25–35% have **normal resting QTc**; metoprolol is inferior to nadolol! |
| **Brugada Syndrome** | ***SCN5A* ONLY** (~20%; predominantly oligogenic!) | **Type 1 coved ST $\ge 2$ mm in V1–V2**; events during **sleep / FEVER** | **Aggressive antipyretics**, avoid `BrugadaDrugs.org`, **ICD** (symptomatic), **quinidine** | Testing disputed minor genes generates harmful VUS; *SCN5A*-negative does **not** rule out BrS |
| **CPVT** | *RYR2* (AD), *CASQ2* (AR), *CALM1–3*, *TRDN*, *TECRL* | **Normal resting ECG**; exercise-induced **bidirectional / polymorphic VT** | **Nadolol + Flecainide** + LCSD; avoid competitive sports | Misdiagnosed as "epilepsy"; **ICD shocks can trigger lethal catecholamine storms!** |
| **SQTS** | *KCNH2* (SQT1), *KCNQ1*, *KCNJ2*, *SLC4A3* | **QTc $\le 340$ ms**, tall peaked T-waves, juvenile lone AF | **ICD** (arrest survivors); **Quinidine** (prolongs QT in SQT1!) | Standard hERG blockers (sotalol) fail in SQT1; check QTc at HR <80 bpm |

```mermaid
flowchart TD
    A["Aborted Cardiac Arrest / Unexplained Syncope / Family History of SADS"] --> B["Core Phenotyping (12-Lead + High V1/V2 ECG, Exercise Test, Echo/CMR)"]
    B --> C{"Primary Electrical Phenotype?"}
    C -- "QTc >=480 ms or Recovery QTc Prolongation" --> D["LQTS Panel (KCNQ1, KCNH2, SCN5A) -> Nadolol +/- Mexiletine (LQT3)"]
    C -- "Spontaneous / Provoked Type 1 ST in V1-V2" --> E["SCN5A Testing -> Fever Control, Drug Avoidance, ICD/Quinidine"]
    C -- "Normal Resting ECG + Exercise Bidirectional VT" --> F["CPVT Panel (RYR2, CASQ2, CALM1-3) -> Nadolol + Flecainide +/- LCSD"]
    C -- "QTc <=340 ms + Tall Peaked T-Waves" --> G["SQTS Panel (KCNH2, KCNQ1, KCNJ2, SLC4A3) -> Quinidine / ICD"]
    C -- "Negative Phenotyping (True IVF)" --> H["Broad Channelopathy + Concealed Cardiomyopathy Panel + ICD + Longitudinal Family Follow-up"]
```

!!! tip "Clinical Pearl — Exercise Syncope + Normal Resting ECG = Think CPVT Until Proven Otherwise!"
    In any child or teenager with exercise- or emotion-triggered syncope (even with seizure-like jerking!) and a completely normal resting ECG, **never stop at an EEG**—always perform an **exercise stress test** to exclude **CPVT (*RYR2*)**!

### 3. Case Study & Clinical Reasoning
> **Clinical Vignette:** A 10-year-old boy suffers two episodes of syncope with brief tonic-clonic movements—once while sprinting during soccer and once during an argument with his brother. Neurologic work-up (MRI and EEG) is unremarkable, and both resting 12-lead ECG (QTc 410 ms) and echocardiogram are completely normal. During a treadmill exercise stress test, at a heart rate of 128 bpm, he develops isolated PVCs rapidly escalating to bigeminy and **bidirectional ventricular tachycardia** (alternating beat-to-beat QRS axis by 180°), which resolves promptly upon stopping exercise.
>
> **Diagnostic & Management Reasoning:** Exercise-induced **bidirectional VT** in a structurally normal heart with a normal resting QTc is pathognomonic for **CPVT**. Genetic testing identifies a *de novo* pathogenic missense variant in ***RYR2*** (`p.Arg2474Ser`). Immediate treatment begins with **nadolol** (maximal tolerated dose) plus **flecainide** (if exercise PVCs persist), strict avoidance of competitive sports, and parental testing/cascade screening of siblings. Crucially, primary-prevention ICD implantation is **avoided** while arrhythmia is well controlled on nadolol + flecainide because inappropriate or painful shocks can precipitate fatal adrenergic storms!
>
> **Case Study Evidence & Citations:** Illustrative pediatric arrhythmia vignette modeled on international CPVT (*RYR2*, [OMIM #604772](https://omim.org/entry/604772)) cohorts highlighting exercise-induced bidirectional VT, nadolol + flecainide efficacy, and avoidance of inappropriate ICD shocks. Supporting evidence: Zeppenfeld K et al., 2022 ESC Guidelines for Ventricular Arrhythmias and Sudden Cardiac Death (*Eur Heart J* 2022; [PMID: 36082357](https://pubmed.ncbi.nlm.nih.gov/36082357/)); Wilde AAM et al., EHRA/HRS/APHRS/LAHRS Expert Consensus on Cardiac Genetic Testing (*Europace* 2022; [PMID: 35413160](https://pubmed.ncbi.nlm.nih.gov/35413160/)).

---

## Self-Assessment & Quick Review

??? question "Question 1: A 28-year-old postpartum woman experiences syncope when awakened abruptly by her baby monitor alarm; her ECG shows QTc 510 ms with low-amplitude notched T-waves. Which gene is most likely mutated, and why is postpartum surveillance critical?"
    **Answer:** ***KCNH2* (LQT2).** Classic LQT2 hallmarks are **notched/bifid T-waves**, **auditory startle triggers**, and a sharply elevated risk of arrhythmic events during the **9-month postpartum period** (driven by abrupt hormonal shifts and sleep disruption). Strict adherence to **nadolol** throughout pregnancy and especially postpartum is life-saving.

??? question "Question 2: Why did ClinGen and the 2022 ESC Arrhythmia Guidelines restrict routine monogenic Brugada Syndrome genetic testing to *SCN5A* alone?"
    **Answer:** Rigorous ClinGen gene-disease validity curation concluded that only ***SCN5A*** (loss-of-function variants present in ~20% of BrS patients) has **Definitive** monogenic causality in Brugada syndrome. All ~20 other historical "Brugada genes" lacked reproducible segregation or case-control enrichment and were downgraded to **Disputed**, meaning testing them only generates confusing VUSs and false-positive family diagnoses.


---

## References & Further Reading

1. Zeppenfeld K, Tfelt-Hansen J, de Riva M, et al. 2022 ESC Guidelines for the management of patients with ventricular arrhythmias and the prevention of sudden cardiac death. *Eur Heart J*. 2022;43(40):3997–4126. [PMID: 36082357](https://pubmed.ncbi.nlm.nih.gov/36082357/)
2. Wilde AAM, Semsarian C, Márquez MF, et al. EHRA/HRS/APHRS/LAHRS Expert Consensus Statement on the state of genetic testing for cardiac diseases. *Europace*. 2022;24(8):1307–1367. [PMID: 35413160](https://pubmed.ncbi.nlm.nih.gov/35413160/)
3. Clinical Genome Resource (ClinGen) Arrhythmia Gene-Disease Validity Curations (LQTS, Brugada *SCN5A*-only, CPVT, SQTS): [clinicalgenome.org](https://clinicalgenome.org/)
4. OMIM Entries #192500 (LQT1), #601144 (Brugada Syndrome), #604772 (CPVT1), #609620 (SQT1): [omim.org/entry/604772](https://omim.org/entry/604772)
5. Clinical Drug Safety Databases for Channelopathies: QT-prolonging drugs ([crediblemeds.org](https://crediblemeds.org/)) & Brugada-avoidance drugs ([brugadadrugs.org](https://www.brugadadrugs.org/)).
