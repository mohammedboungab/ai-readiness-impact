"""Génère le rapport fictif livré avec le portfolio depuis la racine du projet."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from core.catalog import PROFILES, use_cases
from core.scoring import priority
from core.report import build_pdf

profile = PROFILES['Comptoir Azur']
cases = use_cases(profile)
for row in cases:
    row['Priorité'] = priority(row['Valeur'],row['Faisabilité'],row['Coût'],row['Risque'])
cases.sort(key=lambda r:r['Priorité'],reverse=True)
target = Path(__file__).resolve().parents[1] / 'portfolio' / 'diagnostic_comptoir_azur.pdf'
target.parent.mkdir(exist_ok=True)
target.write_bytes(build_pdf('Comptoir Azur',profile,cases,cases[0]["Cas d'usage"]))
print(target)
