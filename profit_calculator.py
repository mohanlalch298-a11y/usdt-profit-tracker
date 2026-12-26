"""Simple USDT buy/sell profit calculator."""


def main():
    amount = float(input("Amount invested (INR): "))
    buy_price = float(input("Buy price per USDT (INR): "))
    sell_price = float(input("Sell price per USDT (INR): "))
    fees = float(input("Total fees (INR): "))

    quantity = amount / buy_price
    sale_value = quantity * sell_price
    net_profit = sale_value - amount - fees
    profit_percent = (net_profit / amount) * 100 if amount else 0

    print(f"USDT quantity: {quantity:.4f}")
    print(f"Sale value: Rs {sale_value:.2f}")
    print(f"Net profit: Rs {net_profit:.2f}")
    print(f"Profit percentage: {profit_percent:.2f}%")


if __name__ == "__main__":
    main()
