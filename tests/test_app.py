"""Vérifications fonctionnelles des trois profils et du cas sans besoin."""
from io import BytesIO
from pathlib import Path
from streamlit.testing.v1 import AppTest
from pypdf import PdfReader
from core.catalog import PROFILES, use_cases
from core.report import build_pdf
from core.scoring import priority

ROOT = Path(__file__).resolve().parents[1]

def test_three_profiles_and_empty_tasks():
    app = AppTest.from_file(str(ROOT / 'app.py')).run(timeout=30)
    assert not app.exception
    for name in PROFILES:
        app.sidebar.selectbox[0].select(name).run(timeout=30)
        assert not app.exception
        assert '100' in app.metric[0].value
    app.multiselect[0].set_value([]).run(timeout=30)
    assert not app.exception
    assert app.metric[1].value == '0'

def test_questionnaire_recalculates():
    app = AppTest.from_file(str(ROOT / 'app.py')).run(timeout=30)
    app.select_slider[2].set_value(4).run(timeout=30)
    assert not app.exception
    assert app.metric[0].value == '52.5 / 100'

def test_pdf_content():
    profile = PROFILES['Comptoir Azur']
    cases = use_cases(profile)
    for row in cases:
        row['Priorité'] = priority(row['Valeur'],row['Faisabilité'],row['Coût'],row['Risque'])
    data = build_pdf('Comptoir Azur',profile,cases,cases[0]["Cas d'usage"])
    pdf = PdfReader(BytesIO(data))
    assert len(pdf.pages) == 4
    text = '\n'.join(p.extract_text() for p in pdf.pages)
    for expected in ['Comptoir Azur', '61.25', 'J61-90', 'RGPD', 'CNIL']:
        assert expected in text
