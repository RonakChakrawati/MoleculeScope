"""
Compare two molecules based on their molecular structures.
we compare them by two things
1. A Morgan fingerprint converts molecular structural information into a bit vector
2. The Tanimoto coefficient measures the overlap between two fingerprints:
"""

from rdkit import Chem
from rdkit.Chem import rdFingerprintGenerator
from rdkit.DataStructs import TanimotoSimilarity

"""
• rdFingerprintGenerator: Imports the fingerprint generation functionality.
• GetMorganGenerator(...): Creates a Morgan fingerprint generator.
• TanimotoSimilarity: Imports the similarity calculation function.
• radius=2: Considers molecular environments up to two bonds from each atom.
• 8fpSize=2048: Produces a fingerprint with 2048 bits.
• GetFingerprint(mol1): Generates the first fingerprint.
• TanimotoSimilarity(fp1, fp2): Calculates the similarity score.
"""

generator = rdFingerprintGenerator.GetMorganGenerator(
    radius=2,
    fpSize=2048 
    
)

def calculate_similarity(mol1, mol2):
    if mol1 is None or mol2 is None:
        return None

    fp1 = generator.GetFingerprint(mol1)
    fp2 = generator.GetFingerprint(mol2)

    similarity = TanimotoSimilarity(fp1, fp2)

    return similarity