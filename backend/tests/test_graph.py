from backend.core.graph import build_graph

def test_build_graph_nodes(sample_transactions):
    G = build_graph(sample_transactions)
    all_accounts = set(sample_transactions['sender_id']) | set(sample_transactions['receiver_id'])
    assert set(G.nodes()) == all_accounts

def test_build_graph_edges(sample_transactions):
    G = build_graph(sample_transactions)
    assert G.number_of_edges() == len(sample_transactions)

def test_build_graph_empty():
    import pandas as pd
    df = pd.DataFrame(columns=['sender_id', 'receiver_id', 'amount', 'timestamp', 'transaction_id'])
    G = build_graph(df)
    assert G.number_of_nodes() == 0
