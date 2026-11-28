#!/usr/bin/env python3
import csv,random
from datetime import date,timedelta
from pathlib import Path
base=Path(__file__).resolve().parents[1]; data=base/'data'; data.mkdir(exist_ok=True)
r=random.Random(20261128)
cfg={'Fashion':(.235,['Size or fit','Changed mind','Not as described','Damaged','Late delivery']),'Electronics':(.155,['Defective item','Not as described','Changed mind','Damaged','Late delivery']),'Home':(.105,['Damaged','Not as described','Changed mind','Defective item','Late delivery']),'Sports':(.125,['Size or fit','Changed mind','Defective item','Not as described','Late delivery']),'Beauty':(.065,['Changed mind','Damaged','Not as described','Wrong item','Late delivery'])}
names={'Fashion':['Everyday Tee','Classic Jeans','Knit Sweater','Running Jacket','Casual Dress','Canvas Shoes','Travel Pants','Cotton Hoodie','Linen Shirt','Trail Sneakers'],'Electronics':['Wireless Earbuds','Smart Speaker','USB-C Hub','Portable Charger','Fitness Watch','Bluetooth Headphones','Webcam Pro','Desk Monitor','Wireless Mouse','Mechanical Keyboard'],'Home':['Ceramic Dinner Set','Table Lamp','Cotton Duvet','Storage Rack','Coffee Maker','Wall Mirror','Floor Mat','Cookware Set','Desk Organizer','Reading Chair'],'Sports':['Yoga Mat','Water Bottle','Training Shorts','Tennis Racket','Hiking Pack','Resistance Bands','Cycling Gloves','Basketball','Foam Roller','Sports Socks'],'Beauty':['Daily Moisturizer','Cleansing Balm','Hair Dryer','Face Serum','Makeup Brush Set','Sunscreen SPF50','Shampoo Duo','Nail Care Kit','Body Lotion','Travel Mirror']}
products=[]
for ci,(cat,(rate,reasons)) in enumerate(cfg.items(),1):
 for j,name in enumerate(names[cat],1):
  price=round((12+r.random()*75)*(1.55 if cat=='Electronics' else 1),2); mult=1.5 if j in (3,8) and cat in ('Fashion','Electronics') else (1.25 if j in (3,8) else (.65 if j==10 else 1))
  products.append((f'P{ci:02d}{j:02d}',name,cat,price,min(rate*mult,.48),reasons))
orders=[];returns=[];start=date(2025,1,1)
for oi in range(1,1801):
 oid=f'O{oi:06d}';od=start+timedelta(days=r.randrange(365));n=1+int(r.random()<.46)+int(r.random()<.12)
 for li in range(1,n+1):
  pid,name,cat,price,rate,reasons=r.choice(products);qty=1+int(r.random()<.22)+int(r.random()<.035);line=f'{oid}-{li}'
  orders.append(dict(order_line_id=line,order_id=oid,order_date=od.isoformat(),product_id=pid,product_name=name,category=cat,quantity_ordered=qty,unit_price=f'{price:.2f}',line_sales=f'{price*qty:.2f}'))
  if r.random()<rate:
   q=r.randint(1,qty);reason=r.choice(reasons);chunks=[q]
   if q>1 and r.random()<.3:a=r.randint(1,q-1);chunks=[a,q-a]
   for part in chunks:returns.append(dict(return_id=f'R{len(returns)+1:07d}',order_line_id=line,return_date=min(od+timedelta(days=r.randint(2,45)),date(2025,12,31)).isoformat(),quantity_returned=part,reason=reason,refund_amount=f'{price*part:.2f}'))
returns.append(dict(return_id=f'R{len(returns)+1:07d}',order_line_id='O999999-1',return_date='2025-11-14',quantity_returned=1,reason='Wrong item',refund_amount='24.99'))
for name,rows in [('orders.csv',orders),('returns.csv',returns)]:
 with (data/name).open('w',newline='',encoding='utf-8') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(f'Generated {len(orders)} order lines and {len(returns)} return events (seed 20261128).')
