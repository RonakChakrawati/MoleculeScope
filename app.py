"""Streamlit interface for molecule analysis and batch screening."""

import pandas as pd
import streamlit as st
from rdkit.Chem import Draw

from core.descriptors import calculate_descriptors
from core.functional_groups import detect_functional_groups
from core.molecule import get_basic_info, parse_smiles
from core.rules import check_lipinski
from core.similarity import calculate_similarity


def analyze(smiles):
    molecule = parse_smiles(smiles)
    if molecule is None:
        return None
    descriptors = calculate_descriptors(molecule)
    return {
        "molecule": molecule,
        "basic_info": get_basic_info(molecule),
        "descriptors": descriptors,
        "functional_groups": detect_functional_groups(molecule),
        "lipinski": check_lipinski(descriptors),
    }


def batch_row(smiles):
    result = analyze(smiles)
    if result is None:
        return {"smiles": smiles, "valid": False, "error": "Invalid SMILES"}
    return {
        "smiles": smiles,
        "valid": True,
        **result["basic_info"],
        **result["descriptors"],
        "functional_groups": ", ".join(result["functional_groups"]),
        "lipinski_pass": result["lipinski"]["passes_screening"],
        "lipinski_violations": ", ".join(result["lipinski"]["violations"]),
    }


st.set_page_config(page_title="MoleculeScope", page_icon="🧪", layout="wide")
st.title("MoleculeScope")
st.caption("Explore molecular descriptors and simple screening from SMILES.")
analysis_tab, batch_tab, similarity_tab = st.tabs(["Analyze", "Batch CSV", "Similarity"])

with analysis_tab:
    smiles = st.text_input("SMILES", "CCO", help="Enter a molecular structure as SMILES.")
    if smiles.strip():
        result = analyze(smiles)
        if result is None:
            st.error("Could not parse this SMILES string. Check the structure and try again.")
        else:
            st.image(Draw.MolToImage(result["molecule"], size=(380, 300)), caption="2D structure")
            st.subheader("Basic information")
            st.json(result["basic_info"])
            st.subheader("Molecular descriptors")
            st.dataframe(pd.DataFrame([result["descriptors"]]), hide_index=True, use_container_width=True)
            st.subheader("Functional groups")
            st.write(", ".join(result["functional_groups"]) or "None detected")
            st.subheader("Lipinski Rule of Five")
            outcome = "Passes screening" if result["lipinski"]["passes_screening"] else "Does not pass screening"
            st.write(outcome)
            st.json(result["lipinski"])

with batch_tab:
    st.write("Upload a CSV with a `smiles` column. Invalid rows remain in the results.")
    uploaded = st.file_uploader("SMILES CSV", type="csv")
    if uploaded:
        try:
            source = pd.read_csv(uploaded)
            if "smiles" not in source.columns:
                st.error("CSV must include a column named `smiles`.")
            else:
                output = pd.DataFrame(batch_row(value) for value in source["smiles"].fillna(""))
                st.dataframe(output, hide_index=True, use_container_width=True)
                st.download_button("Download results CSV", output.to_csv(index=False), "moleculescope_results.csv", "text/csv")
        except (UnicodeDecodeError, pd.errors.ParserError) as error:
            st.error(f"Unable to read CSV: {error}")

with similarity_tab:
    first, second = st.columns(2)
    smiles_a = first.text_input("First molecule", "CCO", key="similarity_a")
    smiles_b = second.text_input("Second molecule", "CCCO", key="similarity_b")
    molecule_a, molecule_b = parse_smiles(smiles_a), parse_smiles(smiles_b)
    if molecule_a is None or molecule_b is None:
        st.error("Enter valid SMILES strings for both molecules.")
    else:
        score = calculate_similarity(molecule_a, molecule_b)
        st.metric("Morgan fingerprint Tanimoto similarity", f"{score:.3f}")
        st.caption("Structural similarity does not indicate biological activity.")
