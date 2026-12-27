import pandas as pd
from pathlib import Path

path = Path(__file__).resolve().parent.parent / 'DATASET'
df = pd.read_csv(path / 'orders.csv')
audit = []
def record(issue, count):
    audit.append({'metric': issue, 'count': int(count)})
    print(f'{issue}: {count:,}')
record('Raw rows', len(df))
record('Raw UTC rows', df.created_at.str.endswith('Z').sum())
record('Exact duplicates removed', df.duplicated().sum())
df = df.drop_duplicates().copy()
city_mapping = {'Bangalore':'Bengaluru','BLR':'Bengaluru','bengaluru':'Bengaluru','Bombay':'Mumbai','mumbai':'Mumbai','Gurgaon':'Gurugram','gurugram':'Gurugram','Hyd':'Hyderabad','hyderabad':'Hyderabad'}
record('City spellings corrected', df.city.str.strip().isin(city_mapping).sum())
df['city'] = df.city.str.strip().replace(city_mapping)
mask = df.created_at.str.endswith('Z')
df['created_at_ist'] = pd.to_datetime(df.created_at.where(~mask), format='%Y-%m-%d %H:%M:%S', errors='raise')
df.loc[mask,'created_at_ist'] = pd.to_datetime(df.loc[mask,'created_at'], utc=True).dt.tz_convert('Asia/Kolkata').dt.tz_localize(None)
assert df.created_at_ist.notna().all()
keys = ['order_id','status']
# Verify repeated transaction keys agree after normalization.
fields = [c for c in df.columns if c not in keys + ['created_at','source_system']]
repeated = df[df.duplicated(keys, keep=False)]
assert not repeated.groupby(keys)[fields].nunique(dropna=False).gt(1).any().any(), 'Conflicting duplicate transactions require review'
extra = df.duplicated(keys).sum()
record('Additional duplicates removed', extra)
record('Total duplicates removed', audit[2]['count'] + extra)
df = df.drop_duplicates(keys).copy()
record('Test rows removed', df.is_test.sum())
df = df[~df.is_test].copy()
record('Missing promo codes labelled', df.promo_code.isna().sum())
df['promo_code'] = df.promo_code.fillna('NO_PROMO')
refunds = df[df.status.eq('REFUNDED')].copy()
orders = df[df.status.eq('DELIVERED')].copy()
record('Cancelled rows excluded', df.status.eq('CANCELLED').sum())
record('Cleaned delivered orders', len(orders))
record('Refund rows retained', len(refunds))
assert orders.delivered_minutes.notna().all()
assert orders.order_id.is_unique
assert refunds.gmv.lt(0).all()
orders['order_date'] = orders.created_at_ist.dt.date
orders['hour'] = orders.created_at_ist.dt.hour
orders['hour_band'] = 'Day'
orders.loc[orders.hour.lt(4),'hour_band'] = 'Night'
orders['since_launch'] = orders.created_at_ist.ge(pd.Timestamp('2026-09-28'))
orders['on_time'] = orders.delivered_minutes.le(orders.promised_minutes).astype(int)
orders.to_csv(path / 'cleaned_orders.csv', index=False)
refunds.to_csv(path / 'cleaned_refunds.csv', index=False)
pd.DataFrame(audit).to_csv(path / 'cleaning_summary.csv', index=False)
print('\nOrders by city:\n', orders.city.value_counts())
print('\nSince launch:\n', orders.loc[orders.since_launch,'hour_band'].value_counts())
print('\nDATA CLEANING COMPLETED')
