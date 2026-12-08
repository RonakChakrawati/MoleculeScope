"""Detect functional groups in a molecule."""

from rdkit import Chem


FUNCTIONAL_GROUPS = {
    "Alcohol": "[OX2H][CX4]",
    "Carboxylic Acid": "[CX3](=O)[OX2H1]",
    "Amine": "[NX3;H2,H1;!$(NC=O)]",
    "Carbonyl": "[CX3]=[OX1]"
}
_PATTERNS = {name: Chem.MolFromSmarts(smarts) for name, smarts in FUNCTIONAL_GROUPS.items()}


def detect_functional_groups(molecule):
    if molecule is None:
        return None

    detected = []

    for name, pattern in _PATTERNS.items():
        if molecule.HasSubstructMatch(pattern):
            detected.append(name)

    return detected
