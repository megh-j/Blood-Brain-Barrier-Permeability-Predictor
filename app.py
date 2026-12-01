import streamlit as st
import pandas as pd
import joblib
import requests
from rdkit import Chem
from rdkit.Chem import Descriptors

# --- Page Config ---
st.set_page_config(
    page_title="BBB Permeability Classifier",
    page_icon="🧠",
    layout="centered",
)

# --- Custom Glassmorphism & Card Styling ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .compound-banner {
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 14px;
        padding: 18px 22px;
        margin: 18px 0 22px 0;
        backdrop-filter: blur(10px);
    }
    .compound-label {
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #94a3b8;
        margin-bottom: 4px;
    }
    .compound-name {
        font-size: 1.65rem;
        font-weight: 700;
        color: #f8fafc;
        margin: 0;
    }
    .compound-meta {
        font-size: 0.88rem;
        color: #cbd5e1;
        margin-top: 6px;
    }

    .desc-card {
        background: rgba(255, 255, 255, 0.035);
        border: 1px solid rgba(255, 255, 255, 0.09);
        border-left: 4px solid var(--accent);
        border-radius: 12px;
        padding: 16px 18px;
        margin-bottom: 14px;
        transition: transform 0.18s ease, background 0.18s ease;
    }
    .desc-card:hover {
        transform: translateY(-2px);
        background: rgba(255, 255, 255, 0.06);
    }
    .desc-title {
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: var(--accent);
        margin-bottom: 6px;
    }
    .desc-value {
        font-size: 1.55rem;
        font-weight: 700;
        color: #f8fafc;
        line-height: 1.2;
    }
    .desc-unit {
        font-size: 0.85rem;
        font-weight: 400;
        color: #94a3b8;
        margin-left: 4px;
    }
    .desc-hint {
        font-size: 0.78rem;
        color: #94a3b8;
        margin-top: 6px;
    }

    .result-box {
        border-radius: 14px;
        padding: 20px 24px;
        margin-top: 10px;
        border: 1px solid var(--res-border);
        background: var(--res-bg);
    }
    .result-title {
        font-size: 1.25rem;
        font-weight: 700;
        color: var(--res-color);
        margin: 0 0 6px 0;
    }
    .result-sub {
        font-size: 0.9rem;
        color: #cbd5e1;
        margin: 0;
    }
</style>
""", unsafe_allow_html=True)

# --- Helper Functions ---
@st.cache_resource
def load_model():
    return joblib.load("bbb_rf_model.pkl")

@st.cache_data(show_spinner=False)
def lookup_compound_name(smiles: str):
    """Fetch common name, IUPAC name, and formula from PubChem PUG REST API."""
    url = "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/smiles/property/Title,IUPACName,MolecularFormula/JSON"
    try:
        response = requests.post(url, data={"smiles": smiles}, timeout=6)
        if response.status_code == 200:
            props = response.json()["PropertyTable"]["Properties"][0]
            return {
                "name": props.get("Title") or props.get("IUPACName") or "Unknown Compound",
                "iupac": props.get("IUPACName", "N/A"),
                "formula": props.get("MolecularFormula", "N/A"),
            }
    except Exception:
        pass
    return {"name": "Custom / Unlisted Compound", "iupac": "Not found in PubChem", "formula": "N/A"}

def extract_descriptors(smiles: str):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None
    return {
        "MolWt": round(Descriptors.MolWt(mol), 2),
        "LogP": round(Descriptors.MolLogP(mol), 2),
        "TPSA": round(Descriptors.TPSA(mol), 2),
        "NumHDonors": int(Descriptors.NumHDonors(mol)),
        "NumHAcceptors": int(Descriptors.NumHAcceptors(mol)),
        "NumRotatableBonds": int(Descriptors.NumRotatableBonds(mol)),
    }

# --- Header ---
st.title("🧠 Blood-Brain Barrier (BBB) Permeability Classifier")
st.caption("Predict whether a pharmacological compound crosses the Blood-Brain Barrier using RDKit descriptors and a Random Forest model.")

# --- Quick-Select Example Molecules ---
examples = {
    "Aspirin": "CC(=O)OC1=CC=CC=C1C(=O)O",
    "Caffeine": "CN1C=NC2=C1C(=O)N(C(=O)N2C)C",
    "Dopamine": "NCCc1ccc(O)c(O)c1",
    "Atenolol": "CC(C)NCC(O)COc1ccc(CC(N)=O)cc1",
}

if "smiles_input" not in st.session_state:
    st.session_state.smiles_input = examples["Aspirin"]

st.markdown("**Try an example molecule:**")
btn_cols = st.columns(len(examples))
for col, (label, smi) in zip(btn_cols, examples.items()):
    if col.button(label, use_container_width=True):
        st.session_state.smiles_input = smi

# --- SMILES Input ---
smiles_input = st.text_input("SMILES String", key="smiles_input")

if st.button("Predict Permeability", type="primary", use_container_width=True):
    desc = extract_descriptors(smiles_input.strip())
    if desc is None:
        st.error("Invalid SMILES string. Please check the chemical notation and try again.")
    else:
        # 1. Explicit Compound Identification
        with st.spinner("Identifying compound via PubChem..."):
            info = lookup_compound_name(smiles_input.strip())

        st.markdown(f"""
        <div class="compound-banner">
            <div class="compound-label">Identified Compound</div>
            <div class="compound-name">{info['name']}</div>
            <div class="compound-meta">
                <b>Formula:</b> {info['formula']} &nbsp;|&nbsp; <b>IUPAC:</b> {info['iupac']}
            </div>
        </div>
        """, unsafe_allow_html=True)

        # 2. Prediction Result Banner
        try:
            model = load_model()
            features_df = pd.DataFrame([desc])
            prediction = model.predict(features_df)[0]
            prob_pos = model.predict_proba(features_df)[0][1]

            if prediction == 1:
                confidence = prob_pos
                st.markdown(f"""
                <div class="result-box" style="--res-color:#34d399; --res-border:rgba(52,211,153,0.4); --res-bg:rgba(52,211,153,0.08);">
                    <div class="result-title">✅ BBB Permeable (BBB+)</div>
                    <div class="result-sub">Model Confidence: <b>{confidence:.2%}</b></div>
                </div>
                """, unsafe_allow_html=True)
            else:
                confidence = 1 - prob_pos
                st.markdown(f"""
                <div class="result-box" style="--res-color:#fbbf24; --res-border:rgba(251,191,36,0.4); --res-bg:rgba(251,191,36,0.08);">
                    <div class="result-title">⚠️ Non-Permeable (BBB-)</div>
                    <div class="result-sub">Model Confidence: <b>{confidence:.2%}</b></div>
                </div>
                """, unsafe_allow_html=True)

            st.progress(float(confidence))
        except FileNotFoundError:
            st.error("Model file `bbb_rf_model.pkl` not found. Run `model_training.py` first.")

        # 3. Color-Coded RDKit Descriptor Cards (2x3 Grid)
        st.subheader("Computed RDKit Molecular Descriptors")

        card_specs = [
            ("Molecular Weight", desc["MolWt"], "Da", "#38bdf8", "BBB optimal: < 450 Da"),
            ("LogP (Lipophilicity)", desc["LogP"], "", "#a78bfa", "BBB optimal: 1.0 – 3.0"),
            ("TPSA (Polar Surface Area)", desc["TPSA"], "Å²", "#f472b6", "BBB optimal: < 90 Å²"),
            ("H-Bond Donors", desc["NumHDonors"], "", "#34d399", "BBB optimal: ≤ 3"),
            ("H-Bond Acceptors", desc["NumHAcceptors"], "", "#fbbf24", "BBB optimal: ≤ 7"),
            ("Rotatable Bonds", desc["NumRotatableBonds"], "", "#fb923c", "BBB optimal: ≤ 8"),
        ]

        row1 = st.columns(3)
        row2 = st.columns(3)
        all_cols = row1 + row2

        for col, (title, val, unit, color, hint) in zip(all_cols, card_specs):
            col.markdown(f"""
            <div class="desc-card" style="--accent: {color};">
                <div class="desc-title">{title}</div>
                <div class="desc-value">{val}<span class="desc-unit">{unit}</span></div>
                <div class="desc-hint">{hint}</div>
            </div>
            """, unsafe_allow_html=True)
