# MoleculeScope

MoleculeScope is a small cheminformatics portfolio app for exploring molecules from SMILES. It uses RDKit for parsing, descriptor calculations, SMARTS pattern matching, Morgan fingerprints, and 2D depictions, with a Streamlit interface for interactive and batch use.

## Features

- Parse SMILES and report molecular formula, weight, atom count, and bond count.
- Calculate molecular weight, Crippen LogP, TPSA, hydrogen bond donors and acceptors, rotatable bonds, aromatic rings, and fraction Csp3.
- Match a short set of functional groups: alcohol, carboxylic acid, amine, and carbonyl.
- Apply Lipinski's Rule of Five and report each threshold and violation.
- Compare two molecules using radius-2, 2048-bit Morgan fingerprints and Tanimoto similarity.
- View a 2D structure in the Streamlit app.
- Upload CSV files with a `smiles` column and download descriptor and screening results. Invalid rows are retained with an error indicator.

## Setup

Python 3.10 or newer is recommended. RDKit installation availability depends on the Python version and platform; use a supported Python environment if pip cannot find a compatible wheel.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Run the tests with `python -m pytest tests/ -v`, then start the app with `streamlit run app.py`.

For batch processing, provide a CSV whose header includes `smiles`. A small example is in `data/sample_molecules.csv`.

## Limitations

- Functional-group SMARTS patterns cover only the listed simplified motifs; they are not a complete chemical taxonomy and may overlap (for example, a carboxylic acid also contains a carbonyl).
- Lipinski screening is a heuristic for early compound triage. It does not establish drug-likeness, safety, efficacy, absorption, or clinical suitability.
- Fingerprint similarity depends on the chosen representation and settings. A score is not evidence of shared biological activity.
- The app does not perform 3D conformer analysis, pKa prediction, reaction modeling, or biological prediction.

## Project layout

```text
app.py                  Streamlit interface
core/molecule.py        SMILES parsing and basic information
core/descriptors.py     RDKit molecular descriptors
core/functional_groups.py SMARTS-based group detection
core/rules.py           Lipinski screening
core/similarity.py      Morgan fingerprint similarity
tests/                  Automated tests
data/                   Example input CSV
```
