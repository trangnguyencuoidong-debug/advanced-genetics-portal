from pathlib import Path

BASE_DIR = Path("docs")

PAGES = [
    # Home
    (
        "index.md",
        "Home: Advanced Genetics & AI Study Roadmap",
        [
            "Overview of 12 Modules (Foundational Genetics, Molecular Diagnostics, Clinical Specialties & Medical AI)",
            "Curriculum Standardization & Nomenclature Notes",
            "Personal Study Progress Log & Reference Links (OMIM, ClinVar, GeneReviews)",
        ],
    ),
    # Module 1
    (
        "01-introduction-to-genetics/01-dna-gene-expression.md",
        "1.1–1.2.3 Introduction, DNA Structure, Gene & Gene Expression",
        [
            "1.1. Introduction",
            "1.2. Basic Structure of DNA",
            "1.2.1. The Gene",
            "1.2.2. Transcription and Translation",
            "1.2.3. Regulation of Gene Expression",
        ],
    ),
    (
        "01-introduction-to-genetics/02-chromosomopathies.md",
        "1.3–1.5 Chromosomopathies & Alterations",
        [
            "1.3. Chromosomopathies",
            "1.4. Numerical Alterations",
            "1.5. Structural Alterations",
        ],
    ),
    (
        "01-introduction-to-genetics/03-mendelian-inheritance.md",
        "1.5.1–1.8 Mendelian Inheritance",
        [
            "1.5.1. Phases of Mendelian Genetics",
            "1.6. Autosomal Dominant Inheritance",
            "1.7. Recessive Autosomal Inheritance",
            "1.8. X-linked Inheritance",
        ],
    ),
    (
        "01-introduction-to-genetics/04-non-mendelian-epigenetics.md",
        "1.8.1–1.8.4 Mitochondrial, Epigenetics, Imprinting & Variability",
        [
            "1.8.1. Mitochondrial Genetics",
            "1.8.2. Epigenetics",
            "1.8.3. Genetic Imprinting",
            "1.8.4. Genetic Variability and Disease",
        ],
    ),
    (
        "01-introduction-to-genetics/05-counseling-and-ethics.md",
        "1.9–1.10 Genetic Counseling & Ethical/Legal Aspects",
        [
            "1.9. Genetic Counseling",
            "1.9.1. Genetic Counseling Pre-test",
            "1.9.2. Genetic Counseling Post-test",
            "1.9.3. Preconception Genetic Counseling",
            "1.9.4. Prenatal Genetic Counseling",
            "1.9.5. Preimplantation Genetic Counseling",
            "1.10. Ethical and Legal Aspects",
        ],
    ),
    # Module 2
    (
        "02-diagnostic-techniques/01-fish-qfpcr-cgh-array.md",
        "2.1–2.3 FISH, QF-PCR & CGH Array",
        [
            "2.1. Fluorescence In Situ Hybridization (FISH)",
            "2.2. Quantitative Fluorescent Polymerase Chain Reaction (QF-PCR)",
            "2.3. Comparative Genomic Hybridization (CGH Array)",
        ],
    ),
    (
        "02-diagnostic-techniques/02-sanger-dpcr-ngs.md",
        "2.4–2.5 Sanger Sequencing, Digital PCR & NGS",
        [
            "2.4. Sanger Sequencing",
            "2.4.1. Digital PCR",
            "2.5. Massive Next-Generation Sequencing (NGS)",
        ],
    ),
    (
        "02-diagnostic-techniques/03-mlpa-tppcr-cfdna.md",
        "2.6–2.8 MLPA, TP-PCR & Fetal DNA in Maternal Blood",
        [
            "2.6. Multiplex Ligation-Dependent Probe Amplification (MLPA)",
            "2.7. Microsatellites and TP-PCR in DNA Repeat Expansion Diseases",
            "2.8. Fetal DNA Study in Maternal Blood",
        ],
    ),
    # Module 3
    (
        "03-cardiovascular-diseases/01-cardiomyopathies.md",
        "3.1–3.4 Familial Cardiomyopathies",
        [
            "3.1. Familial Hypertrophic Cardiomyopathy",
            "3.2. Arrhythmogenic Cardiomyopathy of the Right Ventricle",
            "3.3. Familial Dilated Cardiomyopathy",
            "3.4. Left Ventricular Non-Compaction Cardiomyopathy",
        ],
    ),
    (
        "03-cardiovascular-diseases/02-aortic-aneurysms.md",
        "3.5–3.5.2 Aortic Aneurysms, Marfan & Loeys-Dietz Syndromes",
        [
            "3.5. Aortic Aneurysms",
            "3.5.1. Marfan Syndrome",
            "3.5.2. Loeys-Dietz Syndrome",
        ],
    ),
    (
        "03-cardiovascular-diseases/03-channelopathies.md",
        "3.6–3.9 Channelopathies & Arrhythmias",
        [
            "3.6. Long QT Syndrome",
            "3.7. Brugada Syndrome",
            "3.8. Catecholaminergic Polymorphic Ventricular Tachycardia",
            "3.8.1. Idiopathic Ventricular Fibrillation",
            "3.9. Short QT Syndrome",
        ],
    ),
    (
        "03-cardiovascular-diseases/04-congenital-cardiac.md",
        "3.10 Genetics of Congenital Malformations in Cardiology",
        [
            "3.10. Genetics of Congenital Malformations in Cardiology",
        ],
    ),
    # Module 4
    (
        "04-hereditary-cancer/01-hboc.md",
        "4.1–4.1.2 Hereditary Breast and Ovarian Cancer Syndromes",
        [
            "4.1. Hereditary Breast and Ovarian Cancer Syndromes",
            "4.1.1. High-Predisposition Genes",
            "4.1.2. Intermediate Risk Genes",
        ],
    ),
    (
        "04-hereditary-cancer/02-lynch-syndrome.md",
        "4.2–4.7 Lynch Syndrome, MMR/MSI & Lynch-Like Syndrome",
        [
            "4.2. Nonpolyposis Colorectal Cancer Syndrome (Lynch Syndrome)",
            "4.3. Immunohistochemical Study of DNA Repair Proteins",
            "4.4. Microsatellite Instability Study",
            "4.5. MLH1 and PMS2 Genes",
            "4.6. MSH2 and MSH6 Genes",
            "4.7. Lynch-Like Syndrome",
        ],
    ),
    (
        "04-hereditary-cancer/03-polyposis-and-others.md",
        "4.8–4.11.7 Polyposis & Other Hereditary Cancer Syndromes",
        [
            "4.8. Familial Adenomatous Polyposis Syndrome",
            "4.9. APC Gene",
            "4.10. MUTYH Gene",
            "4.11. Other Polyposis",
            "4.11.1. Cowden Syndrome",
            "4.11.2. Li-Fraumeni Syndrome",
            "4.11.3. Multiple Endocrine Neoplasms",
            "4.11.4. Neurofibromatosis",
            "4.11.5. Tuberous Sclerosis Complex",
            "4.11.6. Familial Melanoma",
            "4.11.7. Von Hippel-Lindau Disease",
        ],
    ),
    # Module 5
    (
        "05-sensory-organs/01-ocular-genetics.md",
        "5.1–5.7 Genetics of Ocular & Retinal Diseases",
        [
            "5.1. Peripheral Retinal Dystrophies",
            "5.2. Central Retinal Dystrophies",
            "5.3. Syndromic Retinal Dystrophies",
            "5.4. Optic Atrophy",
            "5.5. Corneal Dystrophies",
            "5.6. Ocular Albinism",
            "5.7. Ocular Malformations",
        ],
    ),
    (
        "05-sensory-organs/02-hearing-loss.md",
        "5.8–5.10 Sensorineural & Syndromic Hearing Loss",
        [
            "5.8. Sensorineural Hearing Loss due to Autosomal Dominant/Recessive Inheritance",
            "5.9. Sensorineural Hearing Loss due to Mitochondrial Inheritance",
            "5.10. Syndromic Hearing Loss",
        ],
    ),
    # Module 6
    (
        "06-endocrine-diseases/01-diabetes-growth-gonadal.md",
        "6.1–6.5.1 Diabetes, Parathyroid, Growth & Hypogonadism",
        [
            "6.1. Monogenic Diabetes",
            "6.2. Primary Hypoparathyroidism",
            "6.3. Familial Short Stature and Achondroplasia",
            "6.4. Acromegaly",
            "6.5. Hypogonadism",
            "6.5.1. Kallmann Syndrome",
        ],
    ),
    (
        "06-endocrine-diseases/02-adrenal-metabolic-tumors.md",
        "6.6–6.10 Adrenal, Phosphocalcium, Lipids & Endocrine Tumors",
        [
            "6.6. Congenital Adrenal Hyperplasia",
            "6.7. Genetics of Phosphocalcium Metabolism",
            "6.8. Familial Hypocholesterolemia",
            "6.9. Paraganglioma and Pheochromocytoma",
            "6.10. Medullary Thyroid Carcinoma",
        ],
    ),
    # Module 7
    (
        "07-neurological-diseases/01-neuropathies-ataxias-movement.md",
        "7.1–7.5 Neuropathies, Ataxias, Huntington, Dystonia & Paraparesis",
        [
            "7.1. Hereditary Peripheral Neuropathies",
            "7.2. Hereditary Ataxias",
            "7.3. Huntington's Disease",
            "7.4. Hereditary Dystonia",
            "7.5. Hereditary Paraparesis",
        ],
    ),
    (
        "07-neurological-diseases/02-muscular-dystrophies.md",
        "7.6–7.7 Muscular Dystrophies & Myotonia Congenita",
        [
            "7.6. Muscular Dystrophies",
            "7.6.1. Dystrophinopathies",
            "7.6.2. Facioscapulohumeral Dystrophy",
            "7.6.3. Steinert's Disease",
            "7.7. Myotonia Congenita",
        ],
    ),
    (
        "07-neurological-diseases/03-dementia-als-cadasil.md",
        "7.8–7.10 Dementia, ALS & CADASIL Disease",
        [
            "7.8. Dementia",
            "7.8.1. Alzheimer's Disease",
            "7.8.2. Frontotemporal Dementia",
            "7.9. Amyotrophic Lateral Sclerosis",
            "7.10. CADASIL Disease",
        ],
    ),
    # Module 8
    (
        "08-nephrourological-diseases/01-renal-parenchymal-ahus.md",
        "8.1–8.4 Polycystic Kidney, Tubulopathies, Glomerulopathies & aHUS",
        [
            "8.1. Polycystic Kidney Disease",
            "8.2. Hereditary Tubulopathies",
            "8.3. Hereditary Glomerulopathies",
            "8.4. Atypical Hemolytic Uremic Syndrome",
        ],
    ),
    (
        "08-nephrourological-diseases/02-malformations-gonadal-cancer.md",
        "8.5–8.8 Renal Malformations, Gonadal Dysgenesis & Kidney Cancer",
        [
            "8.5. Congenital Renal and Urothelial System Congenital Malformations",
            "8.6. Malformation Syndromes with Associated Renoureteral Malformation",
            "8.7. Gonadal Dysgenesis",
            "8.8. Hereditary Kidney Cancer",
        ],
    ),
    # Module 9
    (
        "09-pediatric-diseases/01-dysmorphology-neurodevelopment.md",
        "9.1–9.4.3 Dysmorphology, Intellectual Disability, Epilepsy & Neurodevelopment",
        [
            "9.1. Dysmorphology and Syndromology",
            "9.2. Intellectual Disability",
            "9.2.1. Fragile X Syndrome",
            "9.3. Epilepsy and Epileptic Encephalopathies",
            "9.4. Genetics of Neurodevelopment",
            "9.4.1. Maturational Delays",
            "9.4.2. Autism Spectrum Disorder",
            "9.4.3. General Developmental Delay",
        ],
    ),
    (
        "09-pediatric-diseases/02-metabolic-rasopathies.md",
        "9.5–9.7.1 Lysosomal Disorders, Metabolopathies & Rasopathies",
        [
            "9.5. Lysosomal Storage Disorders",
            "9.6. Congenital Metabolopathies",
            "9.7. Rasopathies",
            "9.7.1. Noonan Syndrome",
        ],
    ),
    (
        "09-pediatric-diseases/03-oi-leukodystrophies-cf.md",
        "9.8–9.10 Osteogenesis Imperfecta, Leukodystrophies & Cystic Fibrosis",
        [
            "9.8. Osteogenesis Imperfecta",
            "9.9. Leukodystrophies",
            "9.10. Cystic Fibrosis",
        ],
    ),
    # Module 10
    (
        "10-miscellaneous/01-hematology-metabolic-immune.md",
        "10.1–10.5 Hemophilia, Thalassemias, Hemochromatosis, Porphyrias & PID",
        [
            "10.1. Hemophilia",
            "10.2. Thalassemias",
            "10.3. Hemochromatosis",
            "10.4. Porphyrias",
            "10.5. Variable Primary Immunodeficiency",
        ],
    ),
    (
        "10-miscellaneous/02-autoimmune-storage-vascular.md",
        "10.6–10.10.1 Autoimmune, Cavernomatosis, Wilson, Fabry & Rendu-Osler-Weber",
        [
            "10.6. Genetics of Autoimmune Diseases",
            "10.7. Cavernomatosis",
            "10.8. Wilson's Disease",
            "10.9. Fabry Disease",
            "10.10. Hereditary Hemorrhagic Telangiectasia",
            "10.10.1. Rendu-Osler-Weber Disease",
        ],
    ),
    # Module 11
    (
        "11-ai-in-diagnosis/01-tools-algorithms-multimodal.md",
        "11.1–11.2.4.1 AI Diagnostic Tools, Algorithms & Multimodal Data",
        [
            "11.1. Technologies and Tools for AI-Assisted Diagnosis",
            "11.1.2. Development of Software for AI-Assisted Diagnosis Across Medical Specialties Using ChatGPT",
            "11.1.3. Use of Advanced Algorithms for Rapid and Accurate Analysis of Clinical Signs and Symptoms",
            "11.1.3.1. Data Preprocessing",
            "11.1.3.2. Design and Training of AI Models",
            "11.1.3.3. Implementation and Monitoring",
            "11.1.4. Integration of AI into Diagnostic Devices to Improve Efficiency",
            "11.1.5. AI Tools to Assist in Interpreting Laboratory Test Results Using IBM Watson Health",
            "11.2. Integration of Multimodal Clinical Data for Diagnosis",
            "11.2.1. AI Systems for Combining Image, Laboratory, and Clinical Record Data Using AutoML",
            "11.2.2. Tools for Correlating Multimodal Data Using Enlitic Curie",
            "11.2.2.1. Case Study: Detection and Classification of Brain Tumors",
            "11.2.3. Analyzing Complex Clinical Data Using Flatiron Health's OncologyCloud",
            "11.2.3.1. Case Study: Improving Personalized Treatment for Breast Cancer",
            "11.2.4. Integration of Genomic and Molecular Data into AI-Assisted Diagnosis",
            "11.2.4.1. Practical Implementation",
        ],
    ),
    (
        "11-ai-in-diagnosis/02-datasets-visualization-security.md",
        "11.3–11.4.4.2 Creating, Cleaning, Visualizing & Securing Health Datasets",
        [
            "11.3. Creating and Analyzing Health Datasets Using AI",
            "11.3.1. Development of Clinical Databases for Training AI Models",
            "11.3.2. AI Analysis and Insight Extraction from Large Health Datasets",
            "11.3.3. AI Tools for Cleaning and Preparing Clinical Data",
            "11.3.3.1. AI Tools and Techniques for Data Cleaning",
            "11.3.3.2. Tools and Frameworks",
            "11.3.3.3. Detailed Technical Process",
            "11.3.4. AI Systems for Identifying Trends and Patterns in Health Data",
            "11.3.4.1. Tools and Frameworks for Implementation",
            "11.4. Visualization and Management of Health Data Using AI",
            "11.4.1. AI Tools for Interactive Health Data Visualization",
            "11.4.2. AI Systems for Managing Large Volumes of Clinical Data",
            "11.4.2.1. Practical Example",
            "11.4.2.2. Detailed Technical Example",
            "11.4.3. Dashboards for AI-Based Monitoring of Health Indicators",
            "11.4.3.1. Design and Development",
            "11.4.3.2. Practical Application",
            "11.4.4. AI Technologies for Health Data Management and Security",
            "11.4.4.1. AI-Powered Health Data Management",
            "11.4.4.2. Health Data Security with AI",
        ],
    ),
    (
        "11-ai-in-diagnosis/03-ml-imaging-nlp.md",
        "11.5–11.7.4 Pattern Recognition/ML, Medical Imaging & Clinical NLP",
        [
            "11.5. Pattern Recognition and Machine Learning in Clinical Diagnostics",
            "11.5.1. Machine Learning Techniques for Pattern Recognition in Clinical Data",
            "11.5.2. Early Disease Detection Through Pattern Analysis (PathAI)",
            "11.5.3. Development of Predictive Models for Accurate Diagnoses",
            "11.5.4. Implementation of ML Algorithms in Health Data Interpretation",
            "11.6. Interpretation of Medical Images Using AI",
            "11.6.1. AI Systems for Anomaly Detection and Classification in Medical Images",
            "11.6.2. Deep Learning in X-rays, MRIs, and CT Scans",
            "11.6.3. AI Tools to Improve Diagnostic Imaging Accuracy and Speed",
            "11.6.4. Implementation of AI for Image-Based Clinical Decision-Making",
            "11.7. Natural Language Processing of Medical Records for Clinical Diagnosis",
            "11.7.1. Using NLP to Extract Relevant Information from Medical Records",
            "11.7.2. AI Systems for Analyzing Doctors' Notes and Patient Reports",
            "11.7.3. AI Tools for Summarizing and Classifying Medical Records",
            "11.7.4. NLP Identification of Symptoms and Diagnoses from Clinical Texts",
        ],
    ),
    (
        "11-ai-in-diagnosis/04-validation-rare-challenges.md",
        "11.8–11.10.4 Validation, Rare Diseases & Implementation Challenges",
        [
            "11.8. Validation and Evaluation of AI-Assisted Diagnostic Models",
            "11.8.1. Validating and Testing AI Models in Real-World Clinical Settings",
            "11.8.2. Evaluating Performance and Accuracy of AI Diagnostic Tools",
            "11.8.3. Ensuring Reliability and Ethical Standards in Clinical Diagnosis",
            "11.8.4. Continuous Evaluation Protocols for AI Systems in Healthcare",
            "11.9. AI in the Diagnosis of Rare Diseases",
            "11.9.1. AI Systems Specialized in Rare Disease Identification",
            "11.9.2. Analyzing Atypical Patterns and Complex Symptoms with AI",
            "11.9.3. AI Tools for Early and Accurate Rare Disease Diagnosis",
            "11.9.4. Global AI-Powered Databases for Rare Diseases",
            "11.10. Success Stories and Challenges in AI-Based Diagnostics",
            "11.10.1. Case Studies Where AI Improved Clinical Diagnosis",
            "11.10.2. Challenges in Adopting AI in Clinical Settings",
            "11.10.3. Ethical and Practical Barriers to AI Diagnosis",
            "11.10.4. Strategies for Overcoming Barriers to Medical AI Integration",
        ],
    ),
    # Module 12
    (
        "12-ai-patient-management/01-treatment-indicators-wearables.md",
        "12.1–12.3.4 AI Treatment Systems, Health Indicators & Wearables/IoT",
        [
            "12.1. AI-Assisted Treatment Systems",
            "12.1.1. AI Systems for Therapeutic Decision-Making",
            "12.1.2. Personalizing Treatments Based on Individual Profiles",
            "12.1.3. AI Tools for Managing Medication Dosages and Schedules",
            "12.1.4. Real-Time Treatment Monitoring and Adjustment",
            "12.2. Definition of Indicators for Monitoring Patient Health Status",
            "12.2.1. Establishing Key Parameters Using AI to Monitor Health",
            "12.2.2. Identifying Predictive Indicators of Health and Disease",
            "12.2.3. Early Warning Systems Based on Health Indicators",
            "12.2.4. Continuous Assessment of Patient Health Status",
            "12.3. Tools for Monitoring and Tracking Health Indicators",
            "12.3.1. Mobile Apps and Wearable Devices with AI",
            "12.3.2. Real-Time Analysis of Health Data",
            "12.3.3. Dashboards for AI-Based Visualization and Monitoring",
            "12.3.4. Integration of IoT Devices into Continuous Monitoring",
        ],
    ),
    (
        "12-ai-patient-management/02-procedures-adaptive-protocols.md",
        "12.4–12.6.4 Medical Procedures, ML Therapies & Adaptive Protocols",
        [
            "12.4. AI in the Planning and Execution of Medical Procedures",
            "12.4.1. Optimizing Scheduling of Surgeries and Procedures",
            "12.4.2. Simulation and Practice of Surgical Procedures",
            "12.4.3. Improving Accuracy and Effectiveness of Medical Procedures",
            "12.4.4. Coordination and Management of Surgical Resources",
            "12.5. Machine Learning Algorithms for Determining Therapeutic Treatments",
            "12.5.1. ML for Personalized Treatment Protocols",
            "12.5.2. Predictive Algorithms for Selecting Effective Therapies",
            "12.5.3. Real-Time Treatment Adaptation Systems",
            "12.5.4. Analyzing Effectiveness of Different Treatment Options",
            "12.6. Adaptability and Continuous Updating of Treatment Protocols Using AI",
            "12.6.1. Review and Dynamic Updating of Treatment Protocols",
            "12.6.2. Adapting Protocols to New Discoveries and Data",
            "12.6.3. Continuous Personalization of Treatments",
            "12.6.4. Adaptive Response to Changes in Patient Condition",
        ],
    ),
    (
        "12-ai-patient-management/03-services-emergencies-outcomes.md",
        "12.7–12.10.4 Health Services, Emergencies, Teams & Treatment Outcomes",
        [
            "12.7. Optimizing Health Services with AI Technology",
            "12.7.1. Improving Efficiency and Quality of Healthcare Services",
            "12.7.2. Healthcare Resource Management",
            "12.7.3. Optimizing Hospital Workflows",
            "12.7.4. Reducing Wait Times and Improving Patient Care",
            "12.8. AI in Responding to Public Health Emergencies",
            "12.8.1. Rapid and Efficient Management of Health Crises",
            "12.8.2. Optimizing Resource Allocation During Emergencies",
            "12.8.3. Predicting and Responding to Disease Outbreaks",
            "12.8.4. Emergency Alert and Communication Systems",
            "12.9. Interdisciplinary Collaboration in AI-Assisted Treatments",
            "12.9.1. Promoting Collaboration Across Medical Specialties",
            "12.9.2. Integrating Knowledge and Techniques Across Disciplines",
            "12.9.3. Platforms for Interdisciplinary Communication and Coordination",
            "12.9.4. Forming Multidisciplinary Treatment Teams",
            "12.10. Successful Applications of AI in Disease Treatment",
            "12.10.1. Case Studies of Effective AI Disease Treatment",
            "12.10.2. Impact Assessment on Treatment Outcomes",
            "12.10.3. Innovative Approaches Across Medical Fields",
            "12.10.4. Progress and Challenges in Medical AI Treatments",
        ],
    ),
]


def render_page(title: str, topics: list[str]) -> str:
    lines = [
        f"# {title}",
        "",
        '!!! abstract "Study Status"',
        "    - **Status:** [ ] Not Started | [ ] In Progress | [ ] Completed",
        "    - **Primary References:** [Add textbook / clinical guideline / key paper]",
        "",
    ]

    for topic in topics:
        lines.extend([
            f"## {topic}",
            "",
            "### 1. Core Concepts",
            "- **Mechanism / Principle:** ",
            "- **Associated Genes / Markers / Algorithms:** ",
            "- **Key Clinical or Technical Pearls:** ",
            "",
            "### 2. Clinical Application & Diagnostic / Implementation Workflow",
            "- **Indications / When to Apply:** ",
            "- **Workflow / Result Interpretation:** ",
            "",
            "### 3. Case Study & Personal Notes",
            "> Document clinical cases, real-world examples, or personal insights here.",
            "",
            "---",
            "",
        ])

    lines.extend([
        "## Self-Assessment & Quick Review",
        "",
        '??? question "Question 1: What is the key clinical distinction or practical application of this section?"',
        "    Write your concise summary answer here to test your recall after studying.",
        "",
    ])

    return "\n".join(lines).strip() + "\n"


def main() -> None:
    BASE_DIR.mkdir(parents=True, exist_ok=True)
    created_count = 0

    for rel_path, title, topics in PAGES:
        file_path = BASE_DIR / rel_path
        file_path.parent.mkdir(parents=True, exist_ok=True)
        if not file_path.exists():
            file_path.write_text(render_page(title, topics), encoding="utf-8")
            created_count += 1

    print(f"Done! Created {created_count} English Markdown files in '{BASE_DIR}'.")


if __name__ == "__main__":
    main()
