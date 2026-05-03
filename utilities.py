# ==============================================
# Calvin Truong
# 5/2/26
# DATA 200
# ==============================================
#Helper Functions

import matplotlib.pyplot as plt

from os import system, name

# Function to Clear the Screen
def clear_screen():
    if name == "nt": # User is running Windows
        _ = system('cls')
    else: # User is running Linux or Mac
        _ = system('clear')

# Function to sort the stock list (alphabetical)
def sortStocks(stock_list):
    ## Sort the stock list
    for i in range(len(stock_list)):
        for j in range (i + 1, len(stock_list)):
            if stock_list[i].symbol > stock_list[j].symbol:
                stock_list[i], stock_list[j] = stock_list[j], stock_list[i]


# Function to sort the daily stock data (oldest to newest) for all stocks
def sortDailyData(stock_list):
    for stock in stock_list: 
        seen = {}
        for d in stock.DataList:
            seen[d.date] = d
        stock.DataList = list(seen.values())
        
        for i in range(len(stock.DataList)):
            for j in range(i + 1, len(stock.DataList)):
                if stock.DataList[i].date > stock.DataList[j].date:
                    stock.DataList[i], stock.DataList[j] = stock.DataList[j], stock.DataList[i]
            
# Function to create stock chart
def display_stock_chart(stock_list,symbol):
    for stock in stock_list:
        if stock.symbol == symbol:
            dates = [daily_data.date for daily_data in stock.DataList]
            prices = [daily_data.close for daily_data in stock.DataList]
            plt.plot(dates, prices)
            plt.title(stock.name + " Price History")
            plt.xlabel("Date")
            plt.ylabel("Price")
            plt.show()
            return
    print("Stock is not found.")