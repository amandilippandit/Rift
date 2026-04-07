import pytest
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

@pytest.fixture
def sample_transactions():
    np.random.seed(42)
    n = 50
    accounts = [f"ACC_{i:03d}" for i in range(10)]
    data = {
        'transaction_id': [f"TX_{i}" for i in range(n)],
        'sender_id': np.random.choice(accounts, n),
        'receiver_id': np.random.choice(accounts, n),
        'amount': np.random.uniform(100, 10000, n).round(2),
        'timestamp': pd.date_range('2026-01-01', periods=n, freq='h'),
    }
    df = pd.DataFrame(data)
    df = df[df['sender_id'] != df['receiver_id']].reset_index(drop=True)
    return df

@pytest.fixture
def cycle_transactions():
    base = datetime(2026, 1, 1)
    return pd.DataFrame({
        'transaction_id': ['TX_1', 'TX_2', 'TX_3'],
        'sender_id': ['A', 'B', 'C'],
        'receiver_id': ['B', 'C', 'A'],
        'amount': [1000, 950, 900],
        'timestamp': [base, base + timedelta(hours=1), base + timedelta(hours=2)],
    })
