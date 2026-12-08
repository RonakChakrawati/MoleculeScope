"""
molecule.py handles molecular parsing and basic information.
descriptors.py calculates numerical properties from an already parsed molecule.
SMILES (Simplified Molecular Input Line Entry System) represents a molecular structure as text.
"""


from rdkit import Chem
from rdkit.Chem import Descriptors
from rdkit.Chem import rdMolDescriptors


def parse_smiles(smiles: str):
    """
    Convert a SMILES string into an RDKit molecule.

    Args:
        smiles: Molecular representation in SMILES format.

    Returns:
        RDKit molecule object if valid, otherwise None.
    """

    if not isinstance(smiles, str) or not smiles.strip():
        return None

    try:
        return Chem.MolFromSmiles(smiles)
    except (TypeError, ValueError):
        return None


def get_basic_info(molecule):
    """
    Extract basic molecular information.
    """

    if molecule is None:
        return None

    return {
        "formula": Chem.rdMolDescriptors.CalcMolFormula(molecule),
        "molecular_weight": Descriptors.MolWt(molecule),
        "number_of_atoms": molecule.GetNumAtoms(),
        "number_of_bonds": molecule.GetNumBonds()
    }
