# ⚡🚗 **Global EV Market Analysis & Dashboard (2024–2030)**

An end-to-end data analytics project exploring what drives electric vehicle
prices, sales and adoption, now and in the projected future. 🌍

🔗 **Live dashboard:** https://saisanthosh1308.github.io/EV-MARKET-ANALYSIS/
📓 **Analysis notebook:** [EV_Market_Analysis.ipynb](EV_Market_Analysis.ipynb)
📄 **Notebook as report:** [EV_Market_Analysis.html](EV_Market_Analysis.html)

## 🧰 Tools
Python 🐍 · pandas · NumPy · Matplotlib · Seaborn · JavaScript · Chart.js

## 🔄 What I did
- 🧹 **Cleaned** 1,530 raw rows (duplicates, outliers, missing values, inconsistent text) down to 1,470 clean records
- 🛠️ **Engineered** 12 new features (price per kWh, efficiency, region, era and more)
- 📈 **Descriptive statistics** for every column
- ❓ **15 analytical questions**: 5 pandas, 3 NumPy, 7 visualizations, each with a written insight
- 📊 **Interactive dashboard** with 4 filters, 5 KPIs, 6 charts and a sortable table

## 💡 Key findings
- 🌏 Asia accounts for 58.5% of projected 2030 sales
- 🔋 Each extra kWh of battery adds about $362 to price (regression R² = 0.79)
- 📉 At the same specs, prices fall about $966 per year
- 💎 Premium brands cost about $9,000 more, with no significant rating advantage
- 🏛️ Subsidy level shows no measurable link to sales volume

## 📝 Data note
The dataset is **simulated** (generated with `gen_data.py`, fixed seed) with
deliberate data-quality problems added to practise the full cleaning workflow.
Findings describe this dataset, not the real EV market.

## 📂 Files
| File | Purpose |
|---|---|
| index.html | Interactive dashboard (works offline) |
| EV_Market_Analysis.ipynb | Full analysis with code and insights |
| EV_Market_Analysis.html | Notebook exported as a report |
| ev_market_2024_2030.csv | Raw dataset (with intentional data problems) |
| ev_market_cleaned.csv | Cleaned dataset |
| gen_data.py | Script that generates the raw dataset |
| exports/ | Dashboard PDF and PNG screenshots |
| requirements.txt | Python libraries needed |

## ▶️ Run it yourself
```bash
pip install -r requirements.txt
python gen_data.py            # optional: regenerate the raw data
jupyter notebook EV_Market_Analysis.ipynb
```

## 👤 Author
Sai Santhosh · [GitHub](https://github.com/SaiSanthosh1308)
