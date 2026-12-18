"""
Part 2: RFM Segmentation & Retention Strategy
Run: python rfm_segmentation.py
Outputs: segments.csv, charts/
"""
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os, warnings
warnings.filterwarnings('ignore')

os.makedirs('charts', exist_ok=True)

def load(fn):
    from pathlib import Path
    path = Path(os.environ.get('CHURN_DATA_DIR', 'data')) / fn
    if not path.is_file():
        raise FileNotFoundError(f"Missing {path}. Set CHURN_DATA_DIR to the snapshot directory.")
    return pd.read_csv(path)

df = load('rfm_modeling_snapshot.csv')
if df.empty or df['customer_id'].duplicated().any():
    raise ValueError("Expected a non-empty snapshot with one row per customer")

# Equal feature values receive equal scores even when quantile edges tie.
def quintile_score(values, higher_is_better=True):
    values = pd.to_numeric(values, errors='raise')
    if not np.isfinite(values).all():
        raise ValueError(f"Non-finite values in {values.name}")
    ranks = values.rank(method='average', ascending=higher_is_better)
    return (((ranks - 0.5) / len(ranks) * 5).astype(int) + 1)

df['R_score'] = quintile_score(df['recency_days'], higher_is_better=False)
df['F_score'] = quintile_score(df['frequency_180d'])
M_clip = df['monetary_180d'].clip(upper=df['monetary_180d'].quantile(0.99))
df['M_score'] = quintile_score(M_clip)
df['RFM_total'] = df['R_score'] + df['F_score'] + df['M_score']

# ── Additional Signals ────────────────────────────────────────────────────────
df['high_return'] = (df['return_rate_180d'] > 0.4).astype(int)
df['has_tickets'] = (df['ticket_count_90d'] > 0).astype(int)
df['discount_dependent'] = (df['avg_discount_pct_180d'] > 0.4).astype(int)
df['loyalty_enrolled'] = (~df['loyalty_tier'].isna() & (~df['loyalty_tier'].isin(['None', 'Not Enrolled']))).astype(int)

# ── Segment Assignment ────────────────────────────────────────────────────────
def segment(row):
    r, f, m = row['R_score'], row['F_score'], row['M_score']
    if r >= 4 and f >= 4 and m >= 4:
        return 'Champions'
    elif r >= 3 and f >= 3 and row['loyalty_enrolled'] == 1 and row['high_return'] == 0:
        return 'Loyal Customers'
    elif r <= 2 and f >= 3 and m >= 3:
        return 'At-Risk'
    elif row['discount_dependent'] == 1 and r >= 2:
        return 'Discount-Sensitive'
    elif r <= 2 and f <= 1:
        return 'Dormant'
    elif row['days_since_signup'] <= 60:
        return 'New Customers'
    elif m >= 4 and (row['has_tickets'] == 1 or row['high_return'] == 1):
        return 'High-Value Unhappy'
    else:
        return 'Potential Loyalists'

df['segment_name'] = df.apply(segment, axis=1)

# ── Save segments.csv ─────────────────────────────────────────────────────────
cols = ['customer_id','segment_name','R_score','F_score','M_score','RFM_total',
        'recency_days','frequency_180d','monetary_180d','return_rate_180d',
        'ticket_count_90d','sessions_30d','avg_discount_pct_180d','loyalty_tier','churn_next_60d']
df[cols].to_csv('segments.csv', index=False)
print("segments.csv saved")

# ── Chart: Segment Distribution ───────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
seg_counts = df['segment_name'].value_counts()
colors = ['#4CAF50','#2196F3','#FF5722','#FFC107','#9C27B0','#F44336','#795548','#00BCD4']
axes[0].barh(seg_counts.index, seg_counts.values, color=colors[:len(seg_counts)])
axes[0].set_title('Customers per Segment', fontsize=13)
axes[0].set_xlabel('Count')
for i, v in enumerate(seg_counts.values):
    axes[0].text(v+3, i, str(v), va='center', fontsize=9)

churn_by_seg = df.groupby('segment_name')['churn_next_60d'].mean().sort_values(ascending=False)
bar_colors = ['#F44336' if v > 0.5 else '#FF9800' if v > 0.3 else '#4CAF50' for v in churn_by_seg.values]
axes[1].barh(churn_by_seg.index, churn_by_seg.values*100, color=bar_colors)
axes[1].set_title('Churn Rate by Segment', fontsize=13)
axes[1].set_xlabel('Churn Rate (%)')
for i, v in enumerate(churn_by_seg.values):
    axes[1].text(v*100+0.5, i, f'{v*100:.1f}%', va='center', fontsize=9)
plt.tight_layout()
plt.savefig('charts/segment_overview.png', dpi=120)
plt.close()
print("Chart saved: segment_overview.png")

# ── Chart: RFM Distribution ───────────────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(14, 4))
for ax, col, title in zip(axes, ['recency_days','monetary_180d','frequency_180d'],
                          ['Recency Distribution','Monetary Distribution','Frequency Distribution']):
    for seg, grp in df.groupby('segment_name'):
        ax.hist(grp[col].clip(upper=grp[col].quantile(0.98)), bins=20, alpha=0.5, label=seg)
    ax.set_title(title, fontsize=11)
    ax.set_xlabel(col)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=7)
plt.tight_layout()
plt.savefig('charts/rfm_distributions.png', dpi=120)
plt.close()
print("Chart saved: rfm_distributions.png")

print("\nSegment summary:")
print(df.groupby('segment_name')[['recency_days','frequency_180d','monetary_180d','churn_next_60d']].mean().round(2).to_string())
