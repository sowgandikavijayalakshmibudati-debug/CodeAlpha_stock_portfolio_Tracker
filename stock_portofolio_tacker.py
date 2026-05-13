stock_prices = {
    "AAPL":180,
    "TSLA":250,
    "GOOG":140,
    "MSFT":300
}
Portfolio ={}
print("====== stock portfolio Tracker=====")
total_investment = 0
while True:
    stock_name = input("Enter the stock symbol (or 'DONE' to finish): ").upper()
    if stock_name == "DONE":
        break
    if stock_name not in stock_prices:
        print("Stock not found. Please try again.")
        continue
    quantity = float(input(f"Enter the quantity for {stock_name}: "))
    Portfolio[stock_name] = quantity
print("\n----portfolio summary----")
for stock, quantity in Portfolio.items():
    price = stock_prices[stock]
    total = price * quantity
    total_investment += total
    print(f"Stock: {stock}")
    print(f"Quantity: {quantity}")
    print(f"Price: ${price}")
    print(f"Total Value: ${total}")
    print("--------")
print(f"Total Investment Value: ${total_investment}")
            #save result to  file 
save_option = input("Do you want to save the portfolio summary to a file? (yes/no): ").lower()
if save_option == 'yes':
    with open("portfolio_summary.txt", "w") as file:
        file.write("----portfolio summary----\n")
        for stock, quantity in Portfolio.items():
            price = stock_prices[stock]
            total = price * quantity
            file.write(f"Stock: {stock}\n")
            file.write(f"Quantity: {quantity}\n")
            file.write(f"Price: ${price}\n")
            file.write(f"Total Value: ${total}\n")
            file.write("--------\n")
        file.write(f"Total Investment Value: ${total_investment}\n")
        print("Portfolio summary saved to portfolio_summary.txt")
