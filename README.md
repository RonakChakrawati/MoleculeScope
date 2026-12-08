# MoleculeScope

**A small cheminformatics application for exploring molecules from SMILES.** MoleculeScope uses RDKit to parse molecular structures and calculate descriptors, then presents the results in a Streamlit web app. It also provides a simple Lipinski Rule of Five screen, selected SMARTS-based functional-group matches, Morgan fingerprint similarity, and CSV batch processing.

> MoleculeScope is an educational and portfolio project. Its outputs are computational summaries and screening heuristics, not medical, regulatory, or experimental conclusions.

## Contents

- [Highlights](#highlights)
- [Screenshots](#screenshots)
- [Features](#features)
- [Molecular properties](#molecular-properties)
- [Technology](#technology)
- [Getting started](#getting-started)
- [Using the app](#using-the-app)
- [Batch CSV format](#batch-csv-format)
- [Run the tests](#run-the-tests)
- [Use the core functions](#use-the-core-functions)
- [Project structure](#project-structure)
- [Limitations](#limitations)
- [Future improvements](#future-improvements)

## Highlights

- Enter a SMILES string and see its 2D depiction and calculated properties.
- Explore molecular weight, Crippen LogP, TPSA, hydrogen-bond counts, rotatable bonds, aromatic rings, and fraction Csp3.
- Inspect selected functional-group matches and Lipinski screening results.
- Compare two structures with radius-2 Morgan fingerprints and the Tanimoto coefficient.
- Analyze a CSV of molecules and download the resulting table.
- Run the application locally with Streamlit.

## Screenshots

Screenshots make the project easier to evaluate on GitHub. Capture the running app in a browser and save the images in `docs/screenshots/`. Use these filenames so the README image links work:

| Screenshot file | What to capture | README location |
| --- | --- | --- |
| `docs/screenshots/single-molecule-analysis.png` | Analyze tab with a valid example such as ethanol (`CCO`), showing its 2D structure and result sections. | Main application screenshot below |
| `docs/screenshots/similarity.png` | Similarity tab with both SMILES inputs and the Tanimoto score visible. | Similarity screenshot below |
| `docs/screenshots/batch-csv.png` | Batch CSV tab after uploading a CSV, showing results and the download button. | Batch screenshot below |
| `docs/screenshots/invalid-smiles.png` | Analyze tab with an invalid SMILES and the validation message visible. | Optional: add below the other screenshots |

After saving the images at those paths, replace the matching HTML comments below with the corresponding Markdown image. For example, replace `<!-- Add: docs/screenshots/single-molecule-analysis.png -->` with:

```markdown
![MoleculeScope analyzing ethanol](docs/screenshots/single-molecule-analysis.png)
```

<!-- Add: docs/screenshots/single-molecule-analysis.png -->

<!-- Add: docs/screenshots/similarity.png -->

<!-- Add: docs/screenshots/batch-csv.png -->

### Taking useful screenshots

1. Start the app with `streamlit run app.py` and open the local address printed in the terminal.
2. Use a clean browser window at a readable desktop size; close unrelated tabs and hide personal information.
3. Capture each tab with the important results in view. Resize the page or browser so the screenshot does not cut off the molecule depiction, score, or table.
4. Save PNG files using the exact paths in the table. Create the `docs/screenshots/` folders if they do not exist.
5. Add the images to Git, commit, and push. Then replace the HTML comments above with the image Markdown.

## Features

### Single-molecule analysis

The Analyze tab accepts a SMILES string. When RDKit parses the input, the app displays a 2D depiction, basic molecular information, descriptors, detected functional groups, and a Lipinski screen. Invalid or blank molecular input is handled with a visible message or no analysis, rather than being presented as a successful result.

### Molecular descriptors

RDKit calculates eight properties: molecular weight, Crippen LogP, topological polar surface area (TPSA), hydrogen-bond donors, hydrogen-bond acceptors, rotatable bonds, aromatic rings, and fraction Csp3. Definitions and caveats are in [Molecular properties](#molecular-properties).

### Functional-group matching

The app checks four predefined SMARTS patterns: alcohol, carboxylic acid, amine, and carbonyl. A molecule can match more than one pattern. For example, the carboxylic acid group includes a carbonyl motif, so both labels may appear.

### Lipinski Rule of Five screen

The app evaluates molecular weight, LogP, hydrogen-bond donor count, and hydrogen-bond acceptor count against the commonly used limits. It reports individual checks, violations, and whether the molecule passes the conventional screen (zero or one violations).

### Molecular similarity

The Similarity tab generates radius-2 Morgan fingerprints with 2048 bits for two parsed molecules, then reports their Tanimoto similarity as a score between 0 and 1. Identical fingerprints score 1.0. The score describes overlap under this fingerprint configuration; it does not establish equivalent chemical behavior or biological activity.

### Batch CSV analysis

The Batch CSV tab accepts a comma-separated file with a column named `smiles`. Valid inputs are analyzed and invalid inputs remain in the output with `valid=False` and an error field. The results can be downloaded as a CSV file.

## Molecular properties

| Property | Meaning in this app | Notes |
| --- | --- | --- |
| Molecular formula | Elemental formula calculated by RDKit. | Depends on how the input encodes charge, isotopes, and hydrogen counts. |
| Molecular weight | RDKit molecular weight in daltons (Da). | The Lipinski check uses a threshold of 500 Da. |
| LogP | RDKit Crippen estimate of octanol/water partition behavior. | It is a calculated descriptor, not a measured value. |
| TPSA | Topological polar surface area, in Å². | A 2D molecular descriptor; this app does not model transport or absorption. |
| H-bond donors | RDKit count of hydrogen-bond donor sites. | Used in the Lipinski check with a limit of 5. |
| H-bond acceptors | RDKit count of hydrogen-bond acceptor sites. | Used in the Lipinski check with a limit of 10. |
| Rotatable bonds | RDKit count of rotatable bonds. | The exact count follows RDKit's descriptor definition. |
| Aromatic rings | RDKit count of aromatic rings. | Based on the parsed molecular graph and RDKit aromaticity model. |
| Fraction Csp3 | Fraction of carbon atoms classified as sp3. | A descriptor, not a direct measure of 3D shape. |
| Tanimoto similarity | Fingerprint bit overlap for a pair of molecules. | This project uses Morgan radius 2 and 2048 bits. |

Basic information also includes the number of atoms and bonds in the parsed molecule. These counts refer to the RDKit molecular graph; implicit hydrogens may not be included in the atom count.

## Technology

- **Python** for application logic.
- **RDKit** for SMILES parsing, molecular descriptors, SMARTS matching, 2D depiction, Morgan fingerprints, and Tanimoto similarity.
- **Streamlit** for the interactive browser interface.
- **Pandas** for CSV input and result tables.
- **pytest** for automated tests.

## Getting started

### Requirements

- Python 3.10 or newer is recommended.
- RDKit must be available for your Python version and operating system. If pip cannot install a compatible RDKit distribution, use a Python version and environment supported by the RDKit distribution for your platform.

### Install

From the project directory, create and activate a virtual environment:

```bash
python -m venv .venv
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Launch

```bash
streamlit run app.py
```

Streamlit prints a local URL in the terminal (commonly `http://localhost:8501`). Open that address in a browser while the command is running.

## Using the app

1. Open the **Analyze** tab and enter a SMILES string, such as `CCO` for ethanol or `c1ccccc1` for benzene.
2. Review the generated structure depiction, basic information, descriptors, group matches, and Lipinski result.
3. Open **Similarity** and enter two valid SMILES strings to compare their Morgan fingerprints.
4. Open **Batch CSV**, upload a CSV with a `smiles` column, inspect valid and invalid rows, and use the download button to export the results.

The sample file at `data/sample_molecules.csv` contains a `smiles` column and can be used to try the batch workflow. It includes an intentionally invalid example so the error-row handling can be seen.

## Batch CSV format

At minimum, the CSV needs a header named `smiles`:

```csv
name,smiles
Ethanol,CCO
Acetic acid,CC(=O)O
Benzene,c1ccccc1
```

Additional input columns are accepted but are not copied into the output. The output includes the input SMILES, validity, basic information, all calculated descriptors, functional-group labels, and Lipinski result. Missing SMILES cells are treated as empty strings and returned as invalid rows.

## Run the tests

Run the project test suite from its root directory:

```bash
python -m pytest tests/ -v
```

The tests cover valid and invalid SMILES, ethanol formula and molecular weight, descriptor output, selected functional-group examples, Lipinski pass/fail behavior, and similarity edge cases. They test the analysis functions; they do not replace manual testing of every browser interaction or uploaded CSV format.

## Use the core functions

The chemistry functions can also be used without starting Streamlit:

```python
from core.descriptors import calculate_descriptors
from core.functional_groups import detect_functional_groups
from core.molecule import get_basic_info, parse_smiles
from core.rules import check_lipinski
from core.similarity import calculate_similarity

molecule = parse_smiles("CCO")
if molecule is not None:
    print(get_basic_info(molecule))
    descriptors = calculate_descriptors(molecule)
    print(descriptors)
    print(detect_functional_groups(molecule))
    print(check_lipinski(descriptors))

other = parse_smiles("CCCO")
print(calculate_similarity(molecule, other))
```

`parse_smiles()` returns an RDKit molecule for valid input and `None` when input is empty, the wrong type, or cannot be parsed. The descriptor and group functions also return `None` when passed `None`.

## Project structure

```text
MoleculeScope/
├── app.py                       Streamlit interface and analysis workflows
├── core/
│   ├── molecule.py               SMILES parsing and basic molecular information
│   ├── descriptors.py            RDKit descriptor calculations
│   ├── functional_groups.py      Predefined SMARTS group matching
│   ├── rules.py                  Lipinski Rule of Five screen
│   └── similarity.py             Morgan fingerprint similarity
├── data/
│   └── sample_molecules.csv      Example batch input
├── tests/                        Automated tests for core functions
├── requirements.txt              Python dependencies
└── README.md                     Project documentation
```

Add screenshots under `docs/screenshots/` as described in [Screenshots](#screenshots). That folder is intentionally optional until you add the actual image files.

## Limitations

- The functional-group detector uses four predefined SMARTS patterns. It is a small demonstration, not a complete functional-group classifier or chemical nomenclature system.
- SMARTS matches can overlap. A carboxylic acid may also be reported as a carbonyl because its structure contains that motif.
- Lipinski's Rule of Five is a heuristic often used during early compound triage. Passing does not establish that a molecule is a drug, is safe, is effective, is orally available, or is suitable for clinical use.
- RDKit descriptors are calculated from the input structure and toolkit conventions. They do not substitute for laboratory measurements.
- Morgan/Tanimoto similarity depends on fingerprint type and settings. Similarity alone does not demonstrate shared biological activity, mechanism, or safety profile.
- The app does not calculate 3D conformers, predict pKa, model reactions, search chemical databases, or predict biological activity.
- CSV support is designed for modest files used interactively in a browser session; this project does not provide a database, background job queue, or large-scale processing service.

## Future improvements

Possible next steps include configurable functional-group patterns, additional validation tests for the user interface and CSV workflow, downloadable molecular depictions, richer compound-to-compound comparison, and packaging/deployment automation. These are ideas for future work and are not features of the current application.
