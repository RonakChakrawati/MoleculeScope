from core.molecule import parse_smiles
from core.descriptors import calculate_descriptors

"""
assert checks whether a condition is true.

calculate_descriptors is the name of the function we created in core/descriptors.py.
Its job is to take a molecule as input and calculate eight numerical properties.
"""


def test_invalid_molecule():
    assert calculate_descriptors(None) is None

def test_valid_molecule():
    molecule = parse_smiles("CCO")
    result = calculate_descriptors(molecule)

    assert isinstance(result, dict) 
    assert "molecular_weight" in result
    assert "logP" in result
    assert "tpsa" in result
    assert "h_bond_donors" in result
    assert "h_bond_acceptors" in result
    assert "rotatable_bonds" in result
    assert "aromatic_rings" in result
    assert "fraction_csp3" in result
