import pytest
from core.scoring import score, priority, DIMENSIONS
from core.catalog import PROFILES, use_cases

def answers(level):
    return dict.fromkeys(DIMENSIONS, level)

@pytest.mark.parametrize('level,expected', [(0,0),(1,25),(2,50),(3,75),(4,100)])
def test_endpoints_and_linearity(level, expected):
    assert score(answers(level))[0] == expected

def test_weighted_example():
    value = answers(0)
    value['donnees'] = 4
    assert score(value)[0] == 25
    assert score(PROFILES['Atelier Boréal'])[0] == 33.75

@pytest.mark.parametrize('bad', [-1,5,True,None,1.5,'2'])
def test_invalid_levels(bad):
    value = answers(2)
    value['donnees'] = bad
    with pytest.raises(ValueError):
        score(value)

def test_missing_answer():
    with pytest.raises(ValueError):
        score({})

@pytest.mark.parametrize('level,label', [(0,'Fondations à construire'),(2,'Structuration en cours'),(3,'Expérimentation encadrée')])
def test_labels(level, label):
    assert score(answers(level))[1] == label

def test_score_monotonicity():
    for key in DIMENSIONS:
        value = answers(2)
        baseline = score(value)[0]
        value[key] += 1
        assert score(value)[0] > baseline

@pytest.mark.parametrize('values,total,label', [
    ([4,0,0,0,4],40,'Structuration en cours'),
    ([4,0,4,1,4],70,'Expérimentation encadrée'),
])
def test_exact_thresholds(values,total,label):
    result = score(dict(zip(DIMENSIONS,values)))
    assert result[:2] == (total,label)

def test_priority_extremes():
    assert priority(5,5,1,1) == 100
    assert priority(1,1,5,5) == 0
    assert priority(3,3,3,3) == 50

def test_priority_directions():
    assert priority(4,3,3,3) > priority(3,3,3,3)
    assert priority(3,4,3,3) > priority(3,3,3,3)
    assert priority(3,3,4,3) < priority(3,3,3,3)
    assert priority(3,3,3,4) < priority(3,3,3,3)

@pytest.mark.parametrize('bad', [0,6,None,True,float('nan'),float('inf')])
def test_invalid_priority(bad):
    with pytest.raises(ValueError):
        priority(bad,3,3,3)

def test_catalog_filter_and_adjustments():
    p = dict(PROFILES['Atelier Boréal'])
    rows = use_cases(p)
    assert len(rows) == 2
    assert rows[0]['Faisabilité'] == 2
    assert rows[0]['Risque'] == 3
    p['tasks'] = []
    assert use_cases(p) == []
