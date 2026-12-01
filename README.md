<div align="center">

# 🧠 Blood-Brain Barrier (BBB) Permeability Predictor

**An AI-driven cheminformatics pipeline and interactive web app for predicting Blood-Brain Barrier permeability in early-stage drug discovery.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![RDKit](https://img.shields.io/badge/Cheminformatics-RDKit-2E8B57?style=flat-square)
![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)

</div>

---

## 📌 Overview

Predicting whether a pharmacological compound can cross the Blood-Brain Barrier (BBB) is a critical bottleneck in neuro-pharmaceutical drug discovery, where roughly 98% of small-molecule drugs fail to reach the CNS in therapeutic concentrations. This project bridges computational biology and machine learning by extracting physicochemical molecular descriptors from SMILES strings and classifying compounds as **BBB+ (Permeable)** or **BBB− (Non-Permeable)** using a trained Random Forest model in an interactive Streamlit interface.

![BBB Permeability Predictor UI](preview1.png)(preview2.png)
---

## 📄 Technical Project Report

For a complete breakdown of the biological background, QSAR methodology, preprocessing pipeline, evaluation plots, and literature references, read the report included in this repository:

👉 **[Read the Full Technical Report (`AI_BBB_Report.pdf`)](./AI_BBB_Report.pdf)**

*Includes: Abstract, Dataset Characteristics, Feature Normalization Rationale, Feature Importance Analysis, ROC Curve, Confusion Matrix, Streamlit Prototype Walkthroughs (Aspirin, Caffeine, Atenolol), and References.*

---

## 📊 Model Performance & Key Findings

Trained on the **MoleculeNet BBBP dataset** (2,039 unique chemical compounds; ~76% BBB+ / 24% BBB−) with RDKit SMILES validation, salt stripping, outlier capping, and `StandardScaler` normalization:

| Metric / Finding | Result |
| :--- | :--- |
| **ROC-AUC (AUROC)** | **0.84** |
| **Test Accuracy** | **~83.1%** (287 TP, 52 TN, 47 FP, 22 FN) |
| **Primary Permeability Gatekeeper** | **TPSA** (highest feature importance score, ~0.34), followed by **LogP** and **MW** |
| **Biological Insight** | False negatives largely correspond to compounds utilizing active transport proteins rather than passive diffusion |

---

## ✨ Key Features

* **SMILES Parsing & Compound Lookup:** Converts raw SMILES strings into molecular objects via RDKit and queries the PubChem API to display the compound's common name, IUPAC name, and molecular formula.
* **Automated Descriptor Extraction:** Computes core physicochemical properties linked to passive BBB diffusion and displays them in color coded cards with optimal CNS reference ranges.
* **Machine Learning Classification:** Uses a trained Random Forest classifier to output BBB+/BBB− predictions alongside model confidence scores.
* **Interactive Web Interface:** Built with Streamlit and custom CSS, featuring example molecules (*Aspirin, Caffeine, Dopamine, Atenolol*) for instant testing.

---

## 🧪 Molecular Descriptors Analyzed

| Descriptor | Symbol | Optimal CNS / BBB Range | Relevance |
| :--- | :--- | :--- | :--- |
| **Molecular Weight** | `MolWt` | `< 450 Da` | Smaller molecules diffuse more readily across tight junctions |
| **Lipophilicity** | `LogP` | `1.0 – 3.0` | Balances membrane solubility with aqueous transport |
| **Topological Polar Surface Area** | `TPSA` | `< 90 Å²` | Lower polarity reduces desolvation energy penalties |
| **H-Bond Donors** | `NumHDonors` | `≤ 3` | Excess hydrogen bonding restricts passive diffusion |
| **H-Bond Acceptors** | `NumHAcceptors` | `≤ 7` | High acceptor counts correlate with poor BBB penetration |
| **Rotatable Bonds** | `NumRotatableBonds` | `≤ 8` | Lower molecular flexibility improves permeability |

---

## 🛠️ Tech Stack

| Category | Tools & Libraries |
| :--- | :--- |
| **Language** | Python 3 |
| **Cheminformatics** | RDKit, PubChem PUG REST API |
| **Machine Learning** | Scikit-Learn (Random Forest), Joblib |
| **Data & Visualization** | Pandas, NumPy, Matplotlib, Seaborn |
| **Web Interface** | Streamlit (Custom CSS) |

---

## 📂 Repository Structure

```text
BBB-Permeability-Classifier/
├── app.py                  # Interactive Streamlit web application
├── model_training.py       # RDKit feature extraction & Random Forest training script
├── requirements.txt        # Project dependencies
├── AI_BBB_Report.pdf       # Full 12-page technical project report
└── README.md               # Project documentation
```

---

## 🚀 Getting Started

1. **Clone the repository**
   ```bash
   git clone [https://github.com/YOUR-USERNAME/BBB-Permeability-Classifier.git](https://github.com/YOUR-USERNAME/BBB-Permeability-Classifier.git)
   cd BBB-Permeability-Classifier
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Train the model** *(generates `bbb_rf_model.pkl`)*
   ```bash
   python model_training.py
   ```

4. **Launch the Streamlit app**
   ```bash
   streamlit run app.py
   ```

---

## 👩‍🔬 Author

**Meghna Jagadeep**  
B.Tech Biotechnology — Vellore Institute of Technology (VIT), Vellore  
📫 [Email](mailto:meghnajag24@gmail.com) • [GitHub](https://github.com/megh-j)
