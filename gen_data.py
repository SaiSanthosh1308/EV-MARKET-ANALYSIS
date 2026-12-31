import numpy as np, pandas as pd
rng = np.random.default_rng(42)
N = 1500
countries = {'India':(0.18,'Asia'),'China':(0.22,'Asia'),'USA':(0.15,'North America'),'Germany':(0.10,'Europe'),
 'Norway':(0.05,'Europe'),'UK':(0.08,'Europe'),'Japan':(0.06,'Asia'),'Brazil':(0.06,'South America'),'Australia':(0.05,'Oceania'),'UAE':(0.05,'Asia')}
cn = list(countries); p = np.array([v[0] for v in countries.values()]); p/=p.sum()
country = rng.choice(cn, N, p=p)
brands = ['Tesla','BYD','Tata','Hyundai','Volkswagen','BMW','Nissan','MG','Kia','Mahindra']
brand = rng.choice(brands, N)
body = rng.choice(['SUV','Sedan','Hatchback','Truck','Van'], N, p=[.38,.27,.2,.08,.07])
year = rng.integers(2024, 2031, N)           # 2024-2030 (present + projected future)
battery = np.round(np.clip(rng.normal(62,18,N)+ (year-2024)*2.5 + np.where(body=='Truck',25,0) + np.where(body=='Hatchback',-12,0),25,130),1)
rng_km = np.round(battery*rng.uniform(5.2,7.0,N)).astype(float)
price = np.round(12000 + battery*410 + (body=='SUV')*3500 + (body=='Truck')*9000 + np.isin(brand,['Tesla','BMW'])*9000
                 - (year-2024)*900 + rng.normal(0,3500,N),0)
charge_time = np.round(np.clip(battery/rng.uniform(40,150,N)*60 ,12,600),0)
sales = np.round(np.clip(rng.lognormal(7.3,0.9,N)*(1+(year-2024)*0.18),20,60000)).astype(float)
charge_stations = np.round(rng.lognormal(6.5,0.8,N)*(1+(year-2024)*0.22)).astype(float)
subsidy = np.round(np.where(np.isin(country,['Norway','Germany','India','China']),rng.uniform(1000,5500,N),rng.uniform(0,2500,N)),0)
co2_saved = np.round(sales*rng.uniform(1.6,2.6,N)*(0.5+battery/120),1)
rating = np.round(np.clip(rng.normal(4.1,0.5,N)+ (price<30000)*0.1,1,5),1)
autonomy = rng.choice(['Level 0','Level 1','Level 2','Level 3','Level 4'],N,p=[.15,.25,.4,.17,.03])
df = pd.DataFrame({'vehicle_id':[f'EV{100000+i}' for i in range(N)],'country':country,'brand':brand,'body_type':body,
 'year':year,'battery_kwh':battery,'range_km':rng_km,'price_usd':price,'charge_time_min':charge_time,
 'units_sold':sales,'charging_stations':charge_stations,'govt_subsidy_usd':subsidy,'co2_saved_tonnes':co2_saved,
 'customer_rating':rating,'autonomy_level':autonomy})
# ---- inject dirt ----
for c,f in [('battery_kwh',.04),('price_usd',.03),('customer_rating',.06),('charging_stations',.04),('govt_subsidy_usd',.03)]:
    df.loc[rng.choice(N,int(N*f),replace=False),c]=np.nan
df.loc[rng.choice(N,int(N*.02),replace=False),'country']=lambda_none=None
idx = rng.choice(N,60,replace=False); df.loc[idx,'brand']=df.loc[idx,'brand'].str.upper()
idx = rng.choice(N,40,replace=False); df.loc[idx,'country']=df.loc[idx,'country'].astype(str)+' '
idx = rng.choice(N,25,replace=False); df.loc[idx,'body_type']=df.loc[idx,'body_type'].str.lower()
df.loc[rng.choice(N,8,replace=False),'price_usd']=rng.uniform(450000,900000,8).round()  # outliers
df.loc[rng.choice(N,5,replace=False),'customer_rating']=7.5                              # invalid
df = pd.concat([df, df.sample(30, random_state=1)], ignore_index=True)                    # duplicates
df = df.sample(frac=1, random_state=3).reset_index(drop=True)
df.to_csv('ev_market_2024_2030.csv', index=False)
print(df.shape)
