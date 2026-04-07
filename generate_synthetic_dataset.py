"""
Synthetic fraud dataset generator.
2000 transactions: ~70% innocent, ~30% suspicious (multiple fraud pattern types).
"""

import random
import pandas as pd
from datetime import datetime, timedelta

random.seed(42)
START_DATE = datetime(2024, 3, 1)
rows = []
txn_counter = [1]

def ts(base, delta_hours=0, delta_minutes=0):
    return (base + timedelta(hours=delta_hours, minutes=delta_minutes)).strftime("%Y-%m-%d %H:%M:%S")

def txn_id():
    tid = f"SYN_{txn_counter[0]:05d}"
    txn_counter[0] += 1
    return tid

def rand_day(offset_days_max=90):
    return START_DATE + timedelta(days=random.randint(0, offset_days_max),
                                  hours=random.randint(8, 18),
                                  minutes=random.randint(0, 59))

# ─────────────────────────────────────────────
# BLOCK A — INNOCENT TRANSACTIONS (~1400 rows)
# ─────────────────────────────────────────────

# A1. Salary payroll (300 employees, one salary each)
salary_co_list = ["CORP_ALPHA", "CORP_BETA", "CORP_GAMMA", "STARTUP_X", "GOV_ENTITY"]
for i in range(1, 301):
    corp = random.choice(salary_co_list)
    salary = random.randint(28000, 120000)
    d = rand_day()
    rows.append([txn_id(), corp, f"EMP_{i:04d}", float(salary), ts(d)])

# A2. Retail / e-commerce purchases (400 transactions, varied small amounts)
shops = [f"SHOP_{c}" for c in ["AMAZON", "FLIPKART", "ZOMATO", "SWIGGY", "MYNTRA",
                                "NYKAA", "BIGBASKET", "BLINKIT", "MEESHO", "CRED"]]
for i in range(1, 401):
    cust = f"CUST_{random.randint(1, 500):04d}"
    shop = random.choice(shops)
    amount = round(random.uniform(49, 12000), 2)
    d = rand_day()
    rows.append([txn_id(), cust, shop, amount, ts(d)])

# A3. P2P transfers — organic, irregular cadence, varied amounts (200)
p2p_users = [f"P2P_USER_{i:03d}" for i in range(1, 80)]
for _ in range(200):
    sender, receiver = random.sample(p2p_users, 2)
    amount = round(random.uniform(100, 5000), 2)
    d = rand_day()
    rows.append([txn_id(), sender, receiver, amount, ts(d)])

# A4. Business vendor payments (200) — large legit amounts, infrequent
vendors = [f"VENDOR_{i:03d}" for i in range(1, 40)]
businesses = [f"BIZ_{i:03d}" for i in range(1, 30)]
for _ in range(250):
    biz = random.choice(businesses)
    vendor = random.choice(vendors)
    amount = round(random.uniform(10000, 500000), 2)
    d = rand_day()
    rows.append([txn_id(), biz, vendor, amount, ts(d)])

# A5. Investment / brokerage transfers — large, same sender-receiver pair, spread out (100)
investors = [(f"INVEST_SRC_{i}", f"INVEST_BROKER_{i}") for i in range(1, 21)]
for _ in range(100):
    src, broker = random.choice(investors)
    amount = round(random.uniform(50000, 500000), 2)
    d = rand_day()
    rows.append([txn_id(), src, broker, amount, ts(d)])

# A6. Rent / utility payments (100)
landlords = [f"LANDLORD_{i:02d}" for i in range(1, 20)]
tenants   = [f"TENANT_{i:03d}"   for i in range(1, 80)]
for _ in range(100):
    t = random.choice(tenants)
    l = random.choice(landlords)
    amount = round(random.uniform(8000, 60000), 2)
    d = rand_day()
    rows.append([txn_id(), t, l, amount, ts(d)])

# A7. Slow circular flow (legitimate loan repayments) — takes weeks
for ring_id in range(1, 11):
    accs = [f"LOANRING_{ring_id}_{j}" for j in range(1, 5)]
    base = rand_day()
    for j, (s, r) in enumerate(zip(accs, accs[1:] + [accs[0]])):
        amount = round(random.uniform(4000, 20000), 2)
        rows.append([txn_id(), s, r, amount, ts(base, delta_hours=j * 168)])  # 1 week apart

# ─────────────────────────────────────────────
# BLOCK B — SUSPICIOUS TRANSACTIONS (~600 rows)
# ─────────────────────────────────────────────

# B1. Fast circular rings (3–6 members, money complete lap in <24h) — 8 rings
for ring_id in range(1, 9):
    size = random.randint(3, 6)
    accs = [f"RING_{ring_id}_ACC_{j}" for j in range(1, size + 1)]
    base = START_DATE + timedelta(days=random.randint(0, 80), hours=random.randint(1, 6))
    base_amount = round(random.uniform(3000, 50000), 2)
    # Complete ring multiple times (2-3 laps)
    for lap in range(random.randint(2, 3)):
        for j, (s, r) in enumerate(zip(accs, accs[1:] + [accs[0]])):
            amount = round(base_amount * (0.98 ** (j + lap * size)), 2)
            rows.append([txn_id(), s, r, amount, ts(base, delta_hours=j * 2 + lap * (size * 2 + 4))])

# B2. Smurfing — many small senders → one aggregator → one destination (5 rings)
for ring_id in range(1, 8):
    num_smurfs = random.randint(15, 30)
    aggregator = f"SMURF_AGG_{ring_id}"
    dest = f"SMURF_DEST_{ring_id}"
    base = START_DATE + timedelta(days=random.randint(0, 80))
    for i in range(num_smurfs):
        smurf = f"SMURF_S{ring_id}_{i:02d}"
        amount = round(random.uniform(280, 490), 2)  # just under reporting threshold
        rows.append([txn_id(), smurf, aggregator, amount, ts(base, delta_minutes=i * 12)])
    # Aggregator dumps to destination
    rows.append([txn_id(), aggregator, dest,
                 round(num_smurfs * 380 * 0.97, 2), ts(base, delta_hours=random.randint(6, 12))])

# B3. Fan-out (one source sprays to many receivers rapidly) — 4 actors
for fo_id in range(1, 5):
    source = f"FANOUT_SRC_{fo_id}"
    num_receivers = random.randint(12, 20)
    base = START_DATE + timedelta(days=random.randint(0, 80), hours=random.randint(9, 11))
    for i in range(num_receivers):
        recv = f"FANOUT_R{fo_id}_{i:02d}"
        amount = round(random.uniform(8000, 12000), 2)
        rows.append([txn_id(), source, recv, amount, ts(base, delta_minutes=i * 8)])

# B4. Structuring — single sender splits large amount into sub-10k chunks spread over hours (4 actors)
for struc_id in range(1, 5):
    sender = f"STRUCT_SRC_{struc_id}"
    base = START_DATE + timedelta(days=random.randint(0, 80), hours=9)
    num_txns = random.randint(8, 14)
    for i in range(num_txns):
        recv = f"STRUCT_X{struc_id}_{i:02d}"
        amount = round(random.uniform(9200, 9980), 2)
        rows.append([txn_id(), sender, recv, amount, ts(base, delta_hours=i)])

# B5. Midnight burst — many transactions by same account between 01:00-03:00 (4 accounts)
for burst_id in range(1, 5):
    source = f"BURST_SRC_{burst_id}"
    base = START_DATE + timedelta(days=random.randint(0, 80), hours=1)
    num_txns = random.randint(10, 18)
    for i in range(num_txns):
        recv = f"BURST_R{burst_id}_{i:02d}"
        amount = round(random.uniform(300, 700), 2)
        rows.append([txn_id(), source, recv, amount, ts(base, delta_minutes=i * 4)])

# B6. Synchronized transactions — multiple unrelated pairs transact same amounts at same time (3 groups)
for sync_id in range(1, 4):
    base = START_DATE + timedelta(days=random.randint(0, 80), hours=random.randint(8, 10))
    amount = round(random.uniform(900, 1200), 2)
    num_pairs = random.randint(5, 8)
    for i in range(num_pairs):
        s = f"SYNC_{sync_id}_A{i:02d}"
        r = f"SYNC_{sync_id}_B{i:02d}"
        rows.append([txn_id(), s, r, amount, ts(base, delta_minutes=i * 3)])
        # Same pair repeats multiple times same day
        for rep in range(1, 4):
            rows.append([txn_id(), s, r, amount, ts(base, delta_hours=rep * 2, delta_minutes=i * 3)])

# B7. Layering / wash-trading (repeat circular flow, large amounts, frequent) — 3 groups
for wash_id in range(1, 4):
    accs = [f"WASH_{wash_id}_{j}" for j in range(1, 4)]
    base = START_DATE + timedelta(days=random.randint(0, 60))
    amt = round(random.uniform(20000, 80000), 2)
    for day in range(5):
        for j, (s, r) in enumerate(zip(accs, accs[1:] + [accs[0]])):
            rows.append([txn_id(), s, r, round(amt * (0.99 ** (j + day * 3)), 2),
                         ts(base, delta_hours=day * 24 + j)])

# B8. Dark-hours chain — chain of accounts active only 00:00-03:00 (3 chains)
for dc_id in range(1, 4):
    length = random.randint(5, 8)
    accs = [f"DARK_{dc_id}_{j}" for j in range(1, length + 1)]
    base = START_DATE + timedelta(days=random.randint(0, 80), hours=0, minutes=30)
    amt = round(random.uniform(2000, 8000), 2)
    for j, (s, r) in enumerate(zip(accs, accs[1:] + [accs[0]])):
        rows.append([txn_id(), s, r, round(amt * 0.97 ** j, 2), ts(base, delta_minutes=j * 25)])

# A8. Extra misc innocent top-up (insurance, hospital, school fees, etc.)
misc_senders   = [f"MISC_PAYER_{i:03d}" for i in range(1, 100)]
misc_receivers = [f"MISC_RECV_{i:03d}"  for i in range(1, 60)]
for _ in range(240):
    rows.append([txn_id(), random.choice(misc_senders), random.choice(misc_receivers),
                 round(random.uniform(200, 80000), 2), ts(rand_day())])

# ─────────────────────────────────────────────
# SHUFFLE & EXPORT
# ─────────────────────────────────────────────
random.shuffle(rows)

df = pd.DataFrame(rows, columns=["transaction_id", "sender_id", "receiver_id", "amount", "timestamp"])
df = df.head(2000)  # cap at exactly 2000

out_path = "data/synthetic_2000.csv"
df.to_csv(out_path, index=False)

print(f"✅ Generated {len(df)} transactions → {out_path}")
print(f"   Unique senders  : {df['sender_id'].nunique()}")
print(f"   Unique receivers: {df['receiver_id'].nunique()}")
print(f"   Amount range    : ₹{df['amount'].min():.2f} – ₹{df['amount'].max():.2f}")
