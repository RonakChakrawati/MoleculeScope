"""Calculate numerical properties of a molecule."""

from rdkit.Chem import Descriptors, rdMolDescriptors


def calculate_descriptors(molecule):
    if molecule is None:
        return None

    return {
        "molecular_weight": Descriptors.MolWt(molecule),
        "logP": Descriptors.MolLogP(molecule),
        "tpsa": Descriptors.TPSA(molecule),
        "h_bond_donors": rdMolDescriptors.CalcNumHBD(molecule),
        "h_bond_acceptors": rdMolDescriptors.CalcNumHBA(molecule),
        "rotatable_bonds": rdMolDescriptors.CalcNumRotatableBonds(molecule),
        "aromatic_rings": rdMolDescriptors.CalcNumAromaticRings(molecule),
        "fraction_csp3": rdMolDescriptors.CalcFractionCSP3(molecule)
    }
