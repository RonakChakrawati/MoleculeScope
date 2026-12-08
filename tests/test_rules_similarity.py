from core.descriptors import calculate_descriptors
from core.molecule import parse_smiles
from core.rules import check_lipinski
from core.similarity import calculate_similarity


def test_ethanol_passes_lipinski():
    result = check_lipinski(calculate_descriptors(parse_smiles("CCO")))
    assert result["passes_screening"]
    assert result["violation_count"] == 0


def test_lipinski_allows_one_violation():
    descriptors = {"molecular_weight": 501, "logP": 1, "h_bond_donors": 0, "h_bond_acceptors": 0}
    assert check_lipinski(descriptors)["passes_screening"]


def test_lipinski_rejects_multiple_violations():
    descriptors = {"molecular_weight": 501, "logP": 6, "h_bond_donors": 0, "h_bond_acceptors": 0}
    assert not check_lipinski(descriptors)["passes_screening"]


def test_invalid_lipinski_input():
    assert check_lipinski(None) is None


def test_similarity_identical_molecules():
    molecule = parse_smiles("CCO")
    assert calculate_similarity(molecule, molecule) == 1.0


def test_similarity_invalid_input():
    assert calculate_similarity(None, parse_smiles("CCO")) is None
