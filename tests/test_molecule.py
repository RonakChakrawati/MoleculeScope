
from core.molecule import parse_smiles, get_basic_info
from core.descriptors import calculate_descriptors


def test_invalid_molecule():
    assert calculate_descriptors(None) is None

"""isinstance() checks whether a variable belongs to a particular data type."""
def test_valid_molecule():
    molecule = parse_smiles("CCO")
    result = calculate_descriptors(molecule)

    assert isinstance(result, dict) 

def test_valid_smiles():
    molecule = parse_smiles("CCO")
    assert molecule is not None


def test_invalid_smiles():
    molecule = parse_smiles("INVALID")
    assert molecule is None


def test_empty_smiles():
    assert parse_smiles("") is None


def test_ethanol_formula():
    molecule = parse_smiles("CCO")
    info = get_basic_info(molecule)

    assert info["formula"] == "C2H6O"


def test_ethanol_molecular_weight():
    molecule = parse_smiles("CCO")
    info = get_basic_info(molecule)

    assert abs(info["molecular_weight"] - 46.069) < 0.01
