import pandas as pd
import numpy as np
import joblib
from rdkit import Chem
from rdkit.Chem import Descriptors
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
df = pd.read_csv("BBBP.csv") 

def extract_descriptors(smiles):
    """Compute key physicochemical descriptors from a SMILES string."""
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None
    return {
        "MolWt": Descriptors.MolWt(mol),
        "LogP": Descriptors.MolLogP(mol),
        "TPSA": Descriptors.TPSA(mol),
        "NumHDonors": Descriptors.NumHDonors(mol),
        "NumHAcceptors": Descriptors.NumHAcceptors(mol),
        "NumRotatableBonds": Descriptors.NumRotatableBonds(mol),
    }

def main():
    # Load dataset (standard MoleculeNet BBBP format: 'smiles' and 'p_np' columns)
    df = pd.read_csv("BBBP.csv")

    features = []
    labels = []

    for _, row in df.iterrows():
        desc = extract_descriptors(row["smiles"])
        if desc is not None:
            features.append(desc)
            labels.append(row["p_np"])

    X = pd.DataFrame(features)
    y = np.array(labels)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    print(f"Test Accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print(classification_report(y_test, y_pred))

    # Save trained model for the Streamlit app
    joblib.dump(model, "bbb_rf_model.pkl")
    print("Model saved to bbb_rf_model.pkl")

if __name__ == "__main__":
    main()
