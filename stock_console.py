# ==============================================
# Calvin Truong
# 5/2/26
# DATA 200
# ==============================================
# Summary: This module contains the user interface and logic for a console-based version of the stock manager program.

from datetime import datetime
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart
from os import path
import stock_data


# Main Menu
def main_menu(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Stock Analyzer ---")
        print("1 - Manage Stocks (Add, Update, Delete, List)")
        print("2 - Add Daily Stock Data (Date, Price, Volume)")
        print("3 - Show Report")
        print("4 - Show Chart")
        print("5 - Manage Data (Save, Load, Retrieve)")
        print("0 - Exit Program")
        option = input("Enter Menu Option: ")
        while option not in ["1","2","3","4","5","0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("Stock Analyzer ---")
            print("1 - Manage Stocks (Add, Update, Delete, List)")
            print("2 - Add Daily Stock Data (Date, Price, Volume)")
            print("3 - Show Report")
            print("4 - Show Chart")
            print("5 - Manage Data (Save, Load, Retrieve)")
            print("0 - Exit Program")
            option = input("Enter Menu Option: ")
        if option == "1":
            manage_stocks(stock_list)
        elif option == "2":
            add_stock_data(stock_list)
        elif option == "3":
            display_report(stock_list)
        elif option == "4":
            display_chart(stock_list)
        elif option == "5":
            manage_data(stock_list)
        else:
            clear_screen()
            print("Goodbye")

# Manage Stocks
def manage_stocks(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Stocks ---")
        print("1 - Add Stock")
        print("2 - Update Shares")
        print("3 - Delete Stock")
        print("4 - List Stocks")
        print("0 - Exit Manage Stocks")
        option = input("Enter Menu Option: ")
        while option not in ["1","2","3","4","0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("1 - Add Stock")
            print("2 - Update Shares")
            print("3 - Delete Stock")
            print("4 - List Stocks")
            print("0 - Exit Manage Stocks")
            option = input("Enter Menu Option: ")
        if option == "1":
            add_stock(stock_list)
        elif option == "2":
            update_shares(stock_list)
        elif option == "3":
            delete_stock(stock_list)
        elif option == "4":
            list_stocks(stock_list)
        else:
            print("Returning to Main Menu")

# Add new stock to track
def add_stock(stock_list):
    clear_screen()
    print("Add Stock ---")
    symbol = input("Enter Stock Symbol: ").upper()
    name = input("Enter Company Name: ")
    shares = float(input("Enter Number of Shares: "))
    new_stock = Stock(symbol, name, shares)
    stock_list.append(new_stock)
    print(f"{symbol} added successfully!")
    input("Press Enter to continue.")
        
# Buy or Sell Shares Menu
def update_shares(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Update Shares ---")
        print("1 - Buy Shares")
        print("2 - Sell Shares")
        print("0 - Exit Update Shares")
        option = input("Enter Menu Option: ")
        while option not in ["1", "2", "0"]:
            print("*** Invalid Option - Please Try Again.*** ")
            option = input("Enter Menu Option: ")
        if option == "1":
            buy_stock(stock_list)
        elif option == "2":
            sell_stock(stock_list)
        else:
            print("Returning to Manage Stocks")


# Buy Stocks (add to shares)
def buy_stock(stock_list):
    clear_screen()
    print("Buy Shares ---")
    print("Stock List: [", end = "")
    for stock in stock_list:
        print(stock.symbol, end = "")
    print("]")
    symbol = input("Enter Stock Symbol: ").upper()
    for stock in stock_list:
        if stock.symbol == symbol:
            shares = float(input("Enter Number of Shares to Buy: "))
            stock.buy(shares)
            print(f"Bought {shares} shares of {symbol}. Total shares: {stock.shares}")
            input("Press Enter to continue.")
            return
    print("Stock not found.")
    input("Press Enter to continue.")

# Sell Stocks (subtract from shares)
def sell_stock(stock_list):
    clear_screen()
    print("Sell Shares ---")
    print("Stock List: [", end = "")
    for stock in stock_list: 
        print(stock.symbol, end = "")
    print("]")
    symbol = input("Enter Stock Symbol: ").upper()
    for stock in stock_list:
        if stock.symbol == symbol:
            shares = float(input("Enter Number of Shares to Sell: "))
            stock.sell(shares)
            print(f"Sold {shares} shares of {symbol}. Total shares: {stock.shares}")
            input("Press Enter to continue.")
            return
    print("Stock not found.")
    input("Press Enter to continue.")

# Remove stock and all daily data
def delete_stock(stock_list):
    clear_screen()
    print("Delete Stock ---")
    print("Stock List: [", end = "")
    for stock in stock_list: 
        print(stock.symbol, end = "")
    print("]")
    symbol = input("Enter Stock Symbol to Delete: ").upper()
    for stock in stock_list:
        if stock.symbol == symbol:
            stock_list.remove(stock)
            print(f"{symbol} deleted successfully")
            input("Press Enter to continue.")
            return
    print("Stock not found.")
    input("Press Enter to continue.")

# List stocks being tracked
def list_stocks(stock_list):
    clear_screen()
    print("Stock List ---")
    if len(stock_list) == 0:
        print("No stocks being tracked.")
    else:
        for stock in stock_list:
            print(f"{stock.symbol} - {stock.name} - {stock.shares} shares")
    input("Press Enter to continue.")

# Add Daily Stock Data
def add_stock_data(stock_list):
    clear_screen()
    print("Add Daily Stock Data ---")
    print("Stock List: [", end = "")
    for stock in stock_list:
        print(stock.symbol, end = " ")
    print("]")
    symbol = input("Enter Stock Symbol: ").upper()
    for stock in stock_list:
        if stock.symbol == symbol:
            date_str = input("Enter Date (m/d/yy): ")
            date = datetime.strptime(date_str, "%m/%d/%y")
            close = float(input("Enter Closing Price: "))
            volume = float(input("Enter Volume: "))
            daily_data = DailyData(date, close, volume)
            stock.add_data(daily_data)
            print("Daily data added successfully!")
            input("Press Enter to continue.")
            return
    print("Stock not found.")
    input("Press Enter to continue.")

# Display Report for All Stocks
def display_report(stock_data):
    clear_screen()
    print("Stock Report ---")
    for stock in stock_data:
        print(f"\n{stock.symbol} - {stock.name} - {stock.shares} shares")
        print(f"{'Date':<12} {'Close':>10} {'Volume':>15}")
        print("-" * 40)
        for daily_data in stock.DataList:
            date = daily_data.date.strftime('%m/%d/%y')
            price = '${:,.2f}'.format(daily_data.close)
            volume = daily_data.volume
            print(date, price, volume)
        input("\nPress Enter to continue.")
        

# Display Chart
def display_chart(stock_list):
    print("Stock List: [",end = "")
    for stock in stock_list:
        print(stock.symbol, end = " ")
    print("]")
    symbol = input("Enter Stock Symbol: ").upper()
    display_stock_chart(stock_list, symbol)

# Manage Data Menu
def manage_data(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Data ---")
        print("1 - Save Data")
        print("2 - Load Data")
        print("3 - Retrieve Data from Web")
        print("4 - Import from CSV File")
        print("0 - Exit Manage Data")
        option = input("Enter Menu Option: ")
        while option not in ["1","2","3","4","0"]:
            print("*** Invalid Option - Try Again ***")
            option = input("Enter Menu Option: ")
        if option == "1":
            stock_data.save_stock_data(stock_list)
            print("Data saved!")
            input("Press Enter to continue")
        elif option == "2":
            stock_data.load_stock_data(stock_list)
            print("Data load!")
            input("Press Enter to continue")
        elif option == "3":
            retrieve_from_web(stock_list)
        elif option == "4":
            import_csv(stock_list)
        else:
            print("Returning to Main Menu")


# Get stock price and volume history from Yahoo! Finance using Web Scraping
def retrieve_from_web(stock_list):
    clear_screen()
    print("Retrieve Data from the Web ---")
    date_start = input("Enter Starting Date (m/d/yy): ")
    date_end = input("Enter Ending Date (m/d/yy): ")
    try:
        record_count = stock_data.retrieve_stock_web(date_start, date_end, stock_list)
        print(f"{record_count} records retrieved successfully.")
    except:
        print("Error: Could not retrieve data. Check Chrome Driver path.")
    input("Press Enter to continue.")


# Import stock price and volume history from Yahoo! Finance using CSV Import
def import_csv(stock_list):
    clear_screen()
    print("Import from CSV File ---")
    print("Stock List: [", end = "")
    for stock in stock_list:
        print(stock.symbol, end = " ")
    print("]")
    symbol = input("Enter Stock Symbol: ").upper()
    filename = input("Enter full path to CSV file: ")
    stock_data.import_stock_web_csv(stock_list, symbol, filename)
    print(f"{symbol} data imported successfully.")
    input("Press Enter to continue.")

# Begin program
def main():
    #check for database, create if not exists
    if path.exists("stocks.db") == False:
        stock_data.create_database()
    stock_list = []
    main_menu(stock_list)

# Program Starts Here
if __name__ == "__main__":
    # execute only if run as a stand-alone script
    main()