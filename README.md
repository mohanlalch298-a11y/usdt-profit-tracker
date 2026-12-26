# USDT Profit Tracker

A simple personal project to calculate USDT buy/sell profit and track savings progress.

## What it does

- Calculates how much USDT you get for the amount invested
- Calculates the sale value at your sell price
- Shows net profit after fees and profit percentage

## How to use

Run the calculator:

```bash
python3 profit_calculator.py
```

Then enter:
1. Amount invested (INR)
2. Buy price per USDT (INR)
3. Sell price per USDT (INR)
4. Total fees (INR)

## Formula

```
USDT quantity = amount invested / buy price
Sale value = USDT quantity x sell price
Net profit = sale value - amount invested - fees
```

## Note

This is a personal tracking tool, not financial advice. Crypto prices can move quickly, so always check the final amount you receive before confirming any trade.
