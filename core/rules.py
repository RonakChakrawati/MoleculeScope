"""Apply Lipinski's Rule of Five as an early screening heuristic."""


def check_lipinski(descriptors):
    if descriptors is None:
        return None
    checks = {
        "molecular_weight": descriptors["molecular_weight"] <= 500,
        "logP": descriptors["logP"] <= 5,
        "h_bond_donors": descriptors["h_bond_donors"] <= 5,
        "h_bond_acceptors": descriptors["h_bond_acceptors"] <= 10,
    }
    labels = {
        "molecular_weight": "Molecular weight exceeds 500",
        "logP": "LogP exceeds 5",
        "h_bond_donors": "H-bond donors exceed 5",
        "h_bond_acceptors": "H-bond acceptors exceed 10",
    }
    violations = [labels[name] for name, passed in checks.items() if not passed]
    return {
        "checks": checks,
        "violations": violations,
        "violation_count": len(violations),
        "passes_screening": len(violations) <= 1,
    }


evaluate_lipinski = check_lipinski
