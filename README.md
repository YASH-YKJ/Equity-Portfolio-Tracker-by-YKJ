# Equity Portfolio Tracker

This project tracks stock holdings, fetches live market prices, and calculates profit or loss.  
It also checks if a stock has hit its target price or stop loss.

## Features
- Read portfolio data from a CSV file
- Fetch live stock prices using `yfinance`
- Calculate:
  - Current value
  - Total cost
  - Profit/Loss (₹ and %)
- Show if target or stop loss is reached
- Save results to a CSV file

## Files
- `main.py` – Python code for the tracker
- `portfolio.csv` – Sample portfolio data
- `equity_portfolio_tracker.csv` – Output with live data

## How to Run
1. Install required packages:
      ```bash
      pip install pandas yfinance
