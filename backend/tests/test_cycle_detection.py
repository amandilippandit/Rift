from backend.core.graph import build_graph
from backend.detectors.circular_fund_routing import detect_cycles
import pandas as pd

def test_detects_simple_cycle(cycle_transactions):
    cycle_transactions['timestamp'] = pd.to_datetime(cycle_transactions['timestamp'])
    G = build_graph(cycle_transactions)
    cycles = detect_cycles(G, cycle_transactions)
    assert len(cycles) >= 1
    assert set(cycles[0]) == {'A', 'B', 'C'}
