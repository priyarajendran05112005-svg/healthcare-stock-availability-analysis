import pandas as pd
from pathlib import Path
import sys
base=Path(sys.argv[1]); out=Path(__file__).resolve().parent
v=pd.read_csv(base/'saanjh_visits_clean.csv'); s=pd.read_csv(base/'pharmacy_sales_monthly.csv'); a=pd.read_csv(base/'adverse_event_reports.csv'); m=pd.read_csv(base/'site_map.csv')
assert v.visit_id.is_unique and a.report_id.is_unique and not s.duplicated(['month','branch_id','product_id']).any()
assert m.clinic_id.is_unique and m.branch_id.is_unique
assert set(v.clinic_id)<=set(m.clinic_id) and set(s.branch_id)<=set(m.branch_id)
assert s.stockout_days.between(0,31).all() and s.units_sold.ge(0).all()
assert v.hba1c_pct.dropna().between(0,25).all()
d=v[v.diagnosis.eq('Type 2 diabetes mellitus') & v.visit_date.str[:7].between('2026-01','2026-10')]
t=d.dropna(subset=['hba1c_pct']).sort_values(['visit_date','visit_id']).drop_duplicates(['clinic_id','patient_key'],keep='last').assign(high=lambda x:x.hba1c_pct.ge(8))
p=d.groupby('clinic_id').patient_key.nunique().rename('diabetes_patients').to_frame().join(t.groupby('clinic_id').high.agg(tested='size',high='sum'))
p['high_pct']=100*p.high/p.tested;p['coverage_pct']=100*p.tested/p.diabetes_patients
s=s[s.month.between('2026-01','2026-10') & s.category.eq('Antidiabetic')].copy();s['gross_margin_inr']=s.revenue_inr-s.units_sold*s.unit_cost_inr
q=s.groupby('branch_id').agg(stockout_product_days=('stockout_days','sum'),product_months=('month','size'),revenue_inr=('revenue_inr','sum'),gross_margin_inr=('gross_margin_inr','sum'))
r=m.merge(p,on='clinic_id',validate='one_to_one').merge(q,on='branch_id',validate='one_to_one');r.to_csv(out/'clinic_summary.csv',index=False,float_format='%.2f')
a=a[a.receive_date.str[:7].between('2026-01','2026-10') & a.indication.eq('Type 2 diabetes')].assign(is_serious=lambda x:x.serious.eq('Yes'))
a.groupby('district').is_serious.agg(reports='size',serious_reports='sum').to_csv(out/'district_safety.csv')
print(r.to_string(index=False))
