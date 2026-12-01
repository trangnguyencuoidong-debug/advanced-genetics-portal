# 12.1–12.3.4 AI Treatment Systems, Health Indicators & Wearables/IoT

!!! abstract "Study Status"
    - **Status:** [ ] Not Started | [ ] In Progress | [ ] Completed
    - **Primary References:** Adams R et al. **Prospective Multi-Site Evaluation of the TREWS Sepsis Early-Warning AI System** (*Nat Med* 2022); Perez MV et al. **Apple Heart Study (Wearable Atrial Fibrillation AI)** (*N Engl J Med* 2019); Brown SA et al. **Closed-Loop Automated Insulin Delivery (Control-IQ / AID)** (*N Engl J Med* 2019); **CPIC Pharmacogenomics Guidelines** (*Clin Pharmacol Ther*); Komorowski M et al. **The Artificial Intelligence Clinician (Reinforcement Learning for Sepsis)** (*Nat Med* 2018); Escobar GJ et al. Automated Identification of Adults at Risk for In-Hospital Clinical Deterioration (*N Engl J Med* 2020).

## 12.1. AI-Assisted Treatment Systems

### 1. Core Concepts
- **12.1.1. AI Systems for Therapeutic Decision-Making:** Therapeutic Clinical Decision Support Systems (CDSS) synthesize multimodal clinical status, comorbidities, contraindications, and guideline rules (e.g., NCCN, ESC, CPIC) with ML outcome predictors to recommend optimal first-line and salvage therapies—flagging drug–drug interactions, drug–gene contraindications (*CYP2C19*, *DPYD*, *TPMT*, *HLA-B\*15:02*), and renal/hepatic dose adjustments directly at CPOE order entry!
- **12.1.2. Personalizing Treatments Based on Individual Profiles:** Precision AI combines **pharmacogenomics (PGx)**, **somatic tumor genomics**, **biomarker kinetics**, and **sociodemographic/comorbidity vectors** to estimate **Individualized Treatment Effects (ITE / Conditional Average Treatment Effect, CATE)** using **Causal Machine Learning** (Causal Forests, Uplift Modeling, TARNet)—identifying WHICH specific patients gain meaningful clinical benefit versus those exposed only to toxicity!
- **12.1.3. AI Tools for Managing Medication Dosages and Schedules:** **Model-Informed Precision Dosing (MIPD)** fuses **Bayesian pharmacokinetic/pharmacodynamic (PK/PD) models** with real-time ML (InsightRX, DoseMeRx) to individualize narrow-therapeutic-index drugs (**vancomycin AUC-guided dosing** cutting acute kidney injury by ~40%!, **warfarin** integrating *VKORC1/CYP2C9*, **tacrolimus** post-transplant integrating *CYP3A5*, **chemotherapy** integrating *DPYD/UGT1A1*, and **insulin bolus advisors**)!
- **12.1.4. Real-Time Treatment Monitoring and Adjustment:** **Closed-Loop Therapeutic AI** continuously senses physiological biomarkers and titrates therapy autonomously with clinician safety guardrails—epitomized by FDA-cleared **Automated Insulin Delivery (AID / "artificial pancreas")** systems pairing continuous glucose monitoring (CGM) with Model Predictive Control (MPC) algorithms (increasing glycemic Time-in-Range by +10–15% while slashing severe hypoglycemia!) and closed-loop ICU vasopressor/anesthesia titration prototypes!

## 12.2. Definition of Indicators for Monitoring Patient Health Status

### 1. Core Concepts
- **12.2.1. Establishing Key Parameters Using AI to Monitor Health:** Feature selection and physiological representation learning identify high-signal monitoring indicators across four streams: (1) **Continuous Vitals & Waveforms** (HR, HRV, RR, SpO₂, arterial BP, ECG QT/ST dynamics); (2) **Dynamic Laboratory Trajectories** (lactate slope, creatinine velocity, hs-troponin delta, ctDNA minimal residual disease [MRD]!); (3) **Digital Biomarkers** (gait speed, tremor amplitude, nocturnal cough audio, sleep architecture); and (4) **Electronic Patient-Reported Outcomes (ePROs)** (validated RCTs show systematic oncology ePRO symptom tracking extends median overall survival by **+5 months**!).
- **12.2.2. Identifying Predictive Indicators of Health and Disease:** Unlike static single-point cutoffs (e.g., creatinine $>1.5$ mg/dL), ML temporal models capture **subclinical rate-of-change and multivariate coupling**—detecting subtle compensatory tachycardia + falling pulse pressure + mild tachypnea + rising anion gap hours before overt shock or cardiac arrest!
- **12.2.3. Early Warning Systems Based on Health Indicators:** Next-generation ML Early Warning Systems (EWS) dramatically outperform legacy rule-based scores (MEWS, NEWS2, qSOFA):
  - **TREWS (Targeted Real-Time Early Warning System for Sepsis — *Nat Med* 2022, >590,000 encounters):** Prospective real-world deployment achieved a **1.85-hour reduction in time-to-antibiotics** and a **18.7% relative reduction in sepsis mortality** when clinicians actively confirmed alerts!
  - **Kaiser Permanente Advance Alert Monitor (*NEJM* 2020, >500,000 hospitalizations):** ML inpatient deterioration prediction paired with a rapid-response nurse workflow reduced **30-day mortality by ~16%**!
  - **DeepMind / VA Streams AKI Model (*Nature* 2019):** Predicted severe inpatient acute kidney injury up to **48 hours in advance**!
- **12.2.4. Continuous Assessment of Patient Health Status:** Shifts medicine from episodic "snapshot clinic visits every 3–6 months" to **continuous longitudinal physiological surveillance**, computing dynamic rolling risk trajectories updated with every incoming sensor packet or lab result!

## 12.3. Tools for Monitoring and Tracking Health Indicators

### 1. Core Concepts
- **12.3.1. Mobile Apps and Wearable Devices with AI:** Consumer and medical-grade wearables (smartwatches with PPG + single-lead FDA-cleared ECG, adhesive ECG patches [Zio], Continuous Glucose Monitors [Dexcom/FreeStyle Libre], pulse-oximetry rings, smart inhalers) stream high-frequency physiological data. Landmark **Apple Heart Study (*NEJM* 2019, >419,000 participants)** validated irregular-pulse PPG algorithms with **84% positive predictive value for atrial fibrillation** on subsequent ECG patch confirmation—while highlighting the crucial need to prevent **healthy-user overdiagnosis and anxiety**!
- **12.3.2. Real-Time Analysis of Health Data:** **Edge-to-Cloud Streaming Pipelines** run lightweight on-device anomaly filters (filtering motion artifacts and battery-efficient inference on the wearable/smartphone) before transmitting clinically significant events via encrypted **Bluetooth Low Energy (BLE) $\rightarrow$ MQTT / HL7 FHIR Observation streams** for cloud-scale deep-learning classification!
- **12.3.3. Dashboards for AI-Based Visualization and Monitoring:** Remote Patient Monitoring (RPM) clinical command dashboards aggregate hundreds of outpatients via **exception-based triage** (surfacing ONLY patients crossing calibrated deterioration thresholds—e.g., heart-failure weight gain + thoracic impedance drop + rising resting HR—alongside trend graphs and 1-click telehealth outreach) to prevent clinician burnout!
- **12.3.4. Integration of IoT Devices into Continuous Monitoring:** **Internet of Medical Things (IoMT)** ecosystems unify implantable cardiac devices (ICDs/pacemakers/CardioMEMS pulmonary artery pressure sensors!), smart infusion pumps, home spirometers (transforming **Cystic Fibrosis** remote FEV₁ tracking!), and hospital telemetry into interoperable EHR workflows—mandating strict **FDA medical-device cybersecurity** (mutual TLS, signed firmware OTA updates, network segmentation) to protect life-critical devices from tampering!

| Monitoring & Therapeutic AI Domain | Core Technical Engine | Landmark Clinical Validation / Standard | Measurable Clinical Outcome Impact |
| :--- | :--- | :--- | :--- |
| **Precision Dosing (MIPD / PGx)** | Bayesian PK/PD + ML + CPIC PGx rules | Vancomycin AUC (InsightRX), *DPYD/CYP2C19/VKORC1* | ~40% less vancomycin AKI; prevents fatal fluoropyrimidine/drug toxicity |
| **Closed-Loop Therapy (AID)** | Continuous Sensor + Model Predictive Control (MPC) | Control-IQ / Omnipod 5 (*NEJM* RCTs) | +10–15% glucose Time-in-Range; marked drop in severe hypoglycemia |
| **Hospital Early Warning (EWS)** | Temporal ML + rapid-response clinical workflow | **TREWS (*Nat Med* 2022)**; **Kaiser AAM (*NEJM* 2020)** | **-18.7% sepsis mortality** (TREWS); **-16% 30-day deterioration mortality** |
| **Wearables & IoMT RPM** | Edge PPG/ECG CNN + FHIR streaming + exception triage | **Apple Heart Study (*NEJM* 2019)**; CardioMEMS; Home CF spirometry | Early AF & HF decompensation detection; reduced hospital readmissions |

```mermaid
flowchart LR
    A["Wearables, CGM, Implantable IoMT & EHR Labs (Continuous Streams)"] --> B["Edge Artifact Filtering & Encrypted FHIR / MQTT Ingestion"]
    B --> C["Real-Time Temporal AI / Bayesian PK-PD / MPC Control Engine"]
    C --> D{"Actionable Threshold Crossed?"}
    D -- "Closed-Loop Approved (e.g., AID Insulin)" --> E["Automated Bounded Dose Adjustment with Safety Guardrails"]
    D -- "High-Risk Deterioration (Sepsis / AKI / AF / HF)" --> F["Exception-Based RPM / Ward Dashboard + Top SHAP Drivers"]
    F --> G["Clinician Confirmation & Rapid-Response Intervention -> Outcome Feedback Loop"]
```

!!! tip "Clinical Pearl — Early Warning AI Saves Lives ONLY When Paired With an Actionable Clinical Workflow!"
    Comparing failed EHR sepsis alerts with **TREWS (*Nat Med* 2022)** and **Kaiser AAM (*NEJM* 2020)** reveals the golden law of clinical monitoring AI: **an accurate algorithm alone changes zero outcomes**—mortality drops ONLY when alerts have high PPV (low alert fatigue), clear clinical explanations, and a dedicated rapid-response workflow empowering timely intervention!

### 3. Case Study & Clinical Reasoning
> **Clinical Vignette:** A 58-year-old man with **familial dilated cardiomyopathy (*LMNA*)** and a primary-prevention ICD is enrolled in an **AI-enabled Remote Patient Monitoring (IoMT) heart-failure program** combining daily Bluetooth weight/BP scales, continuous ICD multi-sensor telemetry (thoracic impedance, nocturnal resting heart rate, heart sounds, and activity), and weekly smartphone ePRO symptom checks. Ten days before he feels overt dyspnea, the multisensor AI algorithm flags a rising **decompensation risk index** driven by a subtle 12% drop in thoracic impedance, +7 bpm rise in nocturnal HR, and 1.8 kg fluid weight gain—appearing at the top of the heart-failure nurse's exception dashboard.
>
> **Diagnostic & Management Reasoning:** Rather than waiting for an emergency room admission with acute pulmonary edema, the cardiology team verifies the top contributing sensor trends via a 5-minute telehealth call, doubles his oral loop diuretic for 3 days, checks remote potassium/creatinine, and prevents an unplanned hospitalization! Equally important, **exception-based dashboard triage** ensures nurses manage 300+ remote patients without drowning in false alarms, while **FHIR-integrated PGx/CDSS** automatically checks his renal/electrolyte safety during dose titration!
>
> **Case Study Evidence & Citations:** *Illustrative heart-failure IoMT remote-monitoring vignette modeled on prospective multisensor implantable-device heart-failure prediction (MultiSENSE / HeartLogic) combined with exception-based telehealth escalation.* Supporting evidence: Boehmer JP et al., A Multisensor Algorithm Predicts Heart Failure Events in Patients With Implanted Devices: Results From the MultiSENSE Study (*JACC Heart Fail* 2017; [PMID: 28254128](https://pubmed.ncbi.nlm.nih.gov/28254128/)); Escobar GJ et al., Automated Identification of Adults at Risk for In-Hospital Clinical Deterioration (*N Engl J Med* 2020; [PMID: 33176085](https://pubmed.ncbi.nlm.nih.gov/33176085/)); Adams R et al., Prospective multi-site study of TREWS (*Nat Med* 2022; [PMID: 35864273](https://pubmed.ncbi.nlm.nih.gov/35864273/)).

---

## Self-Assessment & Quick Review

??? question "Question 1: Why did the Kaiser Permanente Advance Alert Monitor (*NEJM* 2020) and TREWS (*Nat Med* 2022) succeed in reducing inpatient mortality where many earlier rule-based sepsis/deterioration alerts failed?"
    **Answer:** Earlier rule-based alerts (like SIRS/qSOFA pop-ups) suffered from **very low positive predictive value (>80–90% false positives)**, causing severe **alert fatigue** and clinician override. Both TREWS and Kaiser AAM combined **well-calibrated temporal ML models** (minimizing false alerts while giving hours of lead time) with **human-centered rapid-response workflows** (dedicated remote monitoring nurses or rapid clinician confirmation), translating predictions directly into faster antibiotics and timely ICU escalation!

??? question "Question 2: In Model-Informed Precision Dosing (MIPD) for oncology and cardiology, how does combining germline pharmacogenomics (*DPYD*, *CYP2C19*, *VKORC1*) with Bayesian PK/PD AI improve medication safety?"
    **Answer:** Germline pharmacogenomics explains inherited baseline metabolic variability (e.g., preventing fatal fluorouracil toxicity in *DPYD* poor metabolizers or clopidogrel failure in *CYP2C19* loss-of-function carriers), while **Bayesian PK/PD AI** dynamically integrates real-time patient weight, age, renal/hepatic function, co-medications, and observed drug trough levels to continuously refine individualized dosing schedules!


---

## References & Further Reading

1. Adams R, Henry KE, Sridharan A, et al. Prospective, multi-site study of patient outcomes after implementation of the TREWS machine learning-based early warning system for sepsis. *Nat Med*. 2022;28(7):1455–1460. [PMID: 35864273](https://pubmed.ncbi.nlm.nih.gov/35864273/)
2. Escobar GJ, Liu VX, Schuler A, Lawson B, Greene JD, Kipnis P. Automated Identification of Adults at Risk for In-Hospital Clinical Deterioration. *N Engl J Med*. 2020;383(20):1951–1960. [PMID: 33176085](https://pubmed.ncbi.nlm.nih.gov/33176085/)
3. Perez MV, Mahaffey KW, Hedlin H, et al.; Apple Heart Study Investigators. Large-Scale Assessment of a Smartwatch to Identify Atrial Fibrillation. *N Engl J Med*. 2019;381(20):1909–1917. [PMID: 31722151](https://pubmed.ncbi.nlm.nih.gov/31722151/)
4. Brown SA, Kovatchev BP, Raghinaru D, et al.; iDCL Trial Research Group. Six-Month Randomized, Multicenter Trial of Closed-Loop Control in Type 1 Diabetes. *N Engl J Med*. 2019;381(18):1707–1717. [PMID: 31618560](https://pubmed.ncbi.nlm.nih.gov/31618560/)
5. Komorowski M, Celi LA, Badawi O, Gordon AC, Faisal AA. The Artificial Intelligence Clinician learns optimal treatment strategies for sepsis in intensive care. *Nat Med*. 2018;24(11):1716–1721. [PMID: 30349085](https://pubmed.ncbi.nlm.nih.gov/30349085/)
6. Boehmer JP, Hariharan R, Devecchi FG, et al. A Multisensor Algorithm Predicts Heart Failure Events in Patients With Implanted Devices: Results From the MultiSENSE Study. *JACC Heart Fail*. 2017;5(3):216–225. [PMID: 28254128](https://pubmed.ncbi.nlm.nih.gov/28254128/)
