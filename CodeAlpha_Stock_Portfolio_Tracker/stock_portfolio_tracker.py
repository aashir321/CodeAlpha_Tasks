import csv
print("Stock Portfolio Tracker")
stocks ={"AAPL": 150.00, "GOOGL": 2800.00, "AMZN": 3400.00, "TSLA": 700.00}
total = 0
with open('stocks.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Stock", "Quantity", "Price", "Investment"])
    while True:
        stock = input("Enter the stock name: ").strip().upper()
    
        if stock not in stocks:
            print("Stock Does not exist. Please try again.")
            continue
        try:
            quantity = int(input("Enter the quantity of stocks: "))
            if quantity <= 0:
                print("Quantity must be a positive integer. Please try again.")
                continue
        except ValueError:
            print("Invalid input for quantity. Please enter a valid integer.")
            continue

        price = stocks[stock]
        investment = price * quantity
        total += investment
        
        print(f"Added {quantity} shares of {stock} at ${price:.2f} each. Total investment: ${investment:.2f}")
        
        writer.writerow([stock, quantity, f"{price:.2f}", f"{investment:.2f}"])
        
        more = input("Do you want to add more stocks? (yes/no): ").strip().lower()
        if more not in ["y", "yes"]:
            break

print(f"Total investment in all stocks: ${total:.2f}")
print("Saving portfolio to stocks.csv...")