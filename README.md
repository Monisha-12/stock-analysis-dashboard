<!-- Data-Driven Stock Analysis Dashboard -->
This project analyzes the performance of Nifty 50 stocks using a complete data pipeline. It involves data extraction, cleaning, transformation, analysis, and visualization to generate meaningful insights for stock market trends.

The dashboard helps users identify top-performing and underperforming stocks, analyze volatility, and understand market behavior.

<!-- Problem Statement -->
Analyze daily stock data (open, close, high, low, volume) and build an interactive dashboard to:

Identify top gainers and losers

Measure volatility and risk

Track cumulative growth

Perform sector-wise and correlation analysis

<!-- Tech Stack -->
Language: Python

Libraries: Pandas, Matplotlib, Seaborn

Database: MySQL

Visualization: Streamlit, Power BI

Tools: VS Code, GitHub

<!-- Project Structure -->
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

<!--  Features -->
🔹 Stock Performance
Top 10 Gainers (Green Stocks)
Top 10 Losers (Red Stocks)

🔹 Market Summary
Total Stocks
Green vs Red Stocks
Average Price
Average Volume

🔹 Volatility Analysis
Calculated using standard deviation of daily returns
Top 10 most volatile stocks

🔹 Cumulative Return
Growth trend over time
Top 5 performing stocks

🔹 Sector-wise Analysis
Average yearly return per sector

🔹 Correlation Analysis
Correlation heatmap between stock prices

🔹 Monthly Trends
Top 5 gainers and losers for each month

<!-- How to Run -->
1. Clone Repository
git clone https://github.com/Monisha-12/stock-analysis-dashboard.git
cd stock-analysis-dashboard

2. Create Virtual Environment
python3 -m venv venv
source venv/bin/activate

3. Install Dependencies
pip install -r requirements.txt

pandas
matplotlib
seaborn
streamlit
mysql-connector-python


4. Run Analysis
python3 scripts/analysis.py

5. Load Data into MySQL
python3 scripts/load_to_db.py

6. Run Dashboard
streamlit run dashboard/streamlit_app.py

<!-- Database Setup -->
CREATE DATABASE stocks_db;
USE stocks_db;

<!-- Visualization using streamlit from mysql data -->
streamlit run dashboard/streamlit_app.py

## 📊 Power BI

Power BI dashboards can be created using the processed CSV outputs.  
Due to platform limitations on macOS, visualization is demonstrated using Streamlit, which provides interactive dashboards for analysis.

<!-- Create Database -->
CREATE DATABASE stocks_db;
USE stocks_db;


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