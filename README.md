stock-analysis-dashboard/
│
├── data/
│   ├── raw_yaml/
│   ├── processed_csv/
│   └── results/
│
├── scripts/
│   ├── extract_yaml.py
│   ├── analysis.py
│   └── load_to_db.py
│
├── dashboard/
│   └── streamlit_app.py
│
├── requirements.txt
└── README.md

<!-- Project Workflow -->
YAML Data → CSV Conversion → Data Cleaning → Analysis (Python)
→ Results (CSV) → MySQL Storage → Streamlit Dashboard → Power BI

<!-- Visualization using streamlit from mysql data -->
streamlit run dashboard/streamlit_app.py

<!-- Create Database -->
CREATE DATABASE stocks_db;
USE stocks_db;

# Run analysis
python3 scripts/analysis.py

<!-- Load Data -->
python3 scripts/load_to_db.py

<!-- Clone Repository -->
git clone https://github.com/your-username/stock-analysis-dashboard.git
cd stock-analysis-dashboard

<!-- Create Virtual Environment -->
python3 -m venv venv
source venv/bin/activate

<!-- Install Dependencies -->
pip install -r requirements.txt

pandas
matplotlib
seaborn
streamlit
mysql-connector-python


---

## Demo video – exact flow (2–3 mins)

Keep it simple and smooth:

1. **Intro (10 sec)**  
   “This is my data-driven stock analysis dashboard.”

2. **Pipeline (20 sec)**  
   Show folders briefly:  
   YAML → CSV → Python → MySQL → Streamlit

3. **Dashboard demo (1.5–2 min)**  
   - Market summary (mention green vs red)
   - Top gainers / losers  
   - Volatility chart  
   - Select a stock → show cumulative return  
   - Sector chart  
   - Correlation heatmap  
   - (Optional) Monthly gainers/losers

4. **Closing (10 sec)**  
   “This helps analyze stock trends and supports data-driven decisions.”

---

## GitHub commit (final)

```bash
git add .
git commit -m "Final project: stock analysis dashboard"
git push