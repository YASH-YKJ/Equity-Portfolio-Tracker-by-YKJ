import pandas as pd
import yfinance as yf

# Step 5.1: Read portfolio
portfolio = pd.read_csv("portfolio.csv")

# Step 5.2: Fetch live prices
data = yf.download(list(portfolio['Ticker']), period="1d", interval="1m", auto_adjust=True)
latest_prices = data['Close'].iloc[-1]

# Step 5.3: Add Live Price
portfolio['Live Price'] = portfolio['Ticker'].map(latest_prices)

# Step 5.4: Calculate financials
portfolio['Current Value'] = portfolio['Quantity'] * portfolio['Live Price']
portfolio['Total Cost'] = portfolio['Quantity'] * portfolio['Buy Price']
portfolio['P/L (₹)'] = portfolio['Current Value'] - portfolio['Total Cost']
portfolio['P/L (%)'] = (portfolio['P/L (₹)'] / portfolio['Total Cost']) * 100

# Step 5.5: Target & Stop loss checks
portfolio['Target Hit'] = portfolio['Live Price'] >= portfolio['Target Price']
portfolio['Stop Loss Hit'] = portfolio['Live Price'] <= portfolio['Stop Loss']

# Step 5.6: Round numeric columns for clean display
num_cols = ['Live Price', 'Current Value', 'Total Cost', 'P/L (₹)', 'P/L (%)']
portfolio[num_cols] = portfolio[num_cols].round(2)

# Step 5.7: Save to CSV (works everywhere, including Replit)
portfolio.to_csv("equity_portfolio_tracker.csv", index=False)

# If you have openpyxl installed, you can also save as Excel:
# portfolio.to_excel("equity_portfolio_tracker.xlsx", index=False)

print("\nPortfolio Tracker saved as 'equity_portfolio_tracker.csv'")
print(portfolio)
