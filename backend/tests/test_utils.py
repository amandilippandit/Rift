from backend.core.utils import fuse_scores

def test_fuse_scores_basic():
    p1 = {'A': 80.0, 'B': 20.0}
    contagion = {'A': 50.0, 'B': 100.0}
    result = fuse_scores(p1, contagion)
    assert result['A'] == 0.6 * 80 + 0.4 * 50
    assert result['B'] == 0.6 * 20 + 0.4 * 100

def test_fuse_scores_empty_contagion():
    p1 = {'A': 50.0}
    result = fuse_scores(p1, {})
    assert result['A'] == 0.6 * 50
