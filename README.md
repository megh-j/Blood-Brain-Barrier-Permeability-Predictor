<div align="center">

# 🧠 Blood-Brain Barrier (BBB) Permeability Predictor

**An AI-driven cheminformatics pipeline and interactive web app for predicting Blood-Brain Barrier permeability of drug-like molecules.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![RDKit](https://img.shields.io/badge/Cheminformatics-RDKit-2E8B57?style=flat-square)
![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)

</div>

---

## 📌 Overview

Predicting whether a pharmacological compound can cross the Blood-Brain Barrier (BBB) is a critical bottleneck in neuro-pharmaceutical drug discovery. This project bridges computational biology and machine learning by extracting physicochemical molecular descriptors from SMILES strings and classifying compounds as **BBB+ (Permeable)** or **BBB− (Non-Permeable)** using a trained Random Forest model—all wrapped in a clean, interactive Streamlit interface.

---

## ✨ Key Features

* **SMILES Parsing & Compound Lookup:** Converts raw SMILES strings into molecular objects via RDKit and queries the PubChem API to display the compound's common name, IUPAC name, and molecular formula.
* **Automated Descriptor Extraction:** Computes six core physicochemical properties linked to passive BBB diffusion and displays them in color-coded cards with optimal CNS reference ranges.
* **Machine Learning Classification:** Uses a trained Random Forest classifier (trained on the MoleculeNet BBBP dataset) to output BBB+/BBB− predictions alongside model confidence scores.
* **Interactive Workflows:** Supports instant single-molecule screening with one-click example drugs (*Aspirin, Caffeine, Dopamine, Atenolol*), with batch CSV screening and export capabilities.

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
├── AI_BBB_Report.pdf       # Technical project report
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
