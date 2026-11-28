#!/usr/bin/env python3
import csv,json
from collections import defaultdict
from pathlib import Path
base=Path(__file__).resolve().parents[1]; data=base/'data'
def read(name):
 with (data/name).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
orders,returns=read('orders.csv'),read('returns.csv'); by_id={x['order_line_id']:x for x in orders}
agg=defaultdict(lambda:[0,0.0,0]); orphan=[]
for r in returns:
 if r['order_line_id'] not in by_id:orphan.append(r);continue
 a=agg[r['order_line_id']];a[0]+=int(r['quantity_returned']);a[1]+=float(r['refund_amount']);a[2]+=1
detail=[]
for o in orders:
 q,refund,n=agg[o['order_line_id']]; qty=int(o['quantity_ordered']);q=min(q,qty);refund=min(refund,float(o['line_sales']))
 detail.append({**o,'quantity_returned':q,'return_event_count':n,'refund_amount':round(refund,2),'quantity_kept':qty-q,'return_flag':int(q>0),'unit_return_rate':q/qty})
def write(name,rows):
 if rows:
  with (data/name).open('w',newline='',encoding='utf-8') as f:
   w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
write('order_return_detail.csv',detail);write('orphan_returns.csv',orphan)
def group(key):
 d=defaultdict(lambda:[0,0,0,0,0.,0.])
 for x in detail:
  a=d[x[key]];a[0]+=int(x['quantity_ordered']);a[1]+=int(x['quantity_returned']);a[2]+=1;a[3]+=int(x['return_flag']);a[4]+=float(x['line_sales']);a[5]+=float(x['refund_amount'])
 return [{key:k,'ordered_units':a[0],'returned_units':a[1],'unit_return_rate':a[1]/a[0],'order_lines':a[2],'returned_order_lines':a[3],'line_return_rate':a[3]/a[2],'gross_sales':round(a[4],2),'refund_amount':round(a[5],2)} for k,a in d.items()]
write('category_return_rates.csv',group('category'))
prod=group('product_id')
for x in prod:
 o=next(y for y in detail if y['product_id']==x['product_id']);x['product_name']=o['product_name'];x['category']=o['category']
write('product_return_rates.csv',prod)
reason=defaultdict(lambda:[0,0.0])
for r in returns:
 if r['order_line_id'] in by_id:reason[r['reason']][0]+=int(r['quantity_returned']);reason[r['reason']][1]+=float(r['refund_amount'])
reasons=[{'reason':k,'returned_units':v[0],'refund_amount':round(v[1],2)} for k,v in sorted(reason.items(),key=lambda q:-q[1][0])]
write('return_reasons.csv',reasons)
ordered=sum(int(x['quantity_ordered']) for x in orders); returned=sum(int(x['quantity_returned']) for x in detail); sales=sum(float(x['line_sales']) for x in detail); refunds=sum(float(x['refund_amount']) for x in detail)
kpi={'source_note':'Synthetic teaching data; not observed company data.','order_line_count':len(orders),'order_count':len(set(x['order_id'] for x in orders)),'return_event_count':len(returns),'matched_return_event_count':sum(x[2] for x in agg.values()),'orphan_return_event_count':len(orphan),'ordered_units':ordered,'returned_units':returned,'unit_return_rate':returned/ordered,'order_lines_with_return':sum(x['return_flag'] for x in detail),'line_return_rate':sum(x['return_flag'] for x in detail)/len(detail),'gross_sales':round(sales,2),'refund_amount':round(refunds,2),'refund_to_sales_rate':refunds/sales,'duplicate_order_line_ids':len(orders)-len(by_id),'over_returned_lines':sum(agg[k][0]>int(o['quantity_ordered']) for k,o in by_id.items())}
(data/'kpi_summary.json').write_text(json.dumps(kpi,indent=2),encoding='utf-8')
manual=[]
for pid in list(dict.fromkeys(x['product_id'] for x in detail))[:5]:
 lines=[x for x in detail if x['product_id']==pid]; denom=sum(int(x['quantity_ordered']) for x in lines); numer=sum(min(sum(int(r['quantity_returned']) for r in returns if r['order_line_id']==x['order_line_id']),int(x['quantity_ordered'])) for x in lines); actual=next(x['unit_return_rate'] for x in prod if x['product_id']==pid); direct=numer/denom
 manual.append({'product_id':pid,'ordered_units':denom,'returned_units_direct':numer,'direct_rate':direct,'reported_rate':actual,'status':'PASS' if abs(direct-actual)<1e-12 else 'FAIL'})
write('manual_product_checks.csv',manual)
cat_rows=group('category')
checks=[{'check':'Order-line IDs unique','status':'PASS' if len(by_id)==len(orders) else 'FAIL','detail':str(len(by_id))+' unique'}, {'check':'Orphan events reported','status':'PASS' if len(orphan)==1 else 'FAIL','detail':str(len(orphan))+' orphan'}, {'check':'Partial and repeated return paths present','status':'PASS' if any(0<x['quantity_returned']<int(x['quantity_ordered']) for x in detail) and any(x['return_event_count']>1 for x in detail) else 'FAIL','detail':'fixture coverage'}, {'check':'Category totals reconcile','status':'PASS' if sum(x['ordered_units'] for x in cat_rows)==ordered and sum(x['returned_units'] for x in cat_rows)==returned else 'FAIL','detail':str(returned)+' / '+str(ordered)+' units'}, {'check':'Five product rates checked directly','status':'PASS' if all(x['status']=='PASS' for x in manual) else 'FAIL','detail':'five sample products'}, {'check':'Five reasons available','status':'PASS' if len(reasons)>=5 else 'FAIL','detail':str(len(reasons))+' reasons'}]
write('validation_checks.csv',checks)
print(json.dumps({'kpis':kpi,'checks':checks},indent=2))
