from core.molecule import parse_smiles
from core.functional_groups import detect_functional_groups


def test_ethanol_has_alcohol():
    molecule = parse_smiles("CCO")
    result = detect_functional_groups(molecule)

    assert "Alcohol" in result


def test_acetic_acid_has_carboxylic_acid():
    molecule = parse_smiles("CC(=O)O")
    result = detect_functional_groups(molecule)

    assert "Carboxylic Acid" in result


def test_invalid_molecule():
    assert detect_functional_groups(None) is None


def test_ethane_has_no_functional_groups():
    molecule = parse_smiles("CC")
    result = detect_functional_groups(molecule)

    assert result == []