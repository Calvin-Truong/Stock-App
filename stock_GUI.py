# ==============================================
# Calvin Truong
# 5/2/26
# DATA 200
# ==============================================
# Summary: This module contains the user interface and logic for a graphical user interface version of the stock manager program.

from datetime import datetime
from os import path
from tkinter import *
from tkinter import ttk
from tkinter import messagebox, simpledialog, filedialog
import csv
import stock_data
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart, sortStocks, sortDailyData

class StockApp:
    def __init__(self):
        self.stock_list = []
        #check for database, create if not exists
        if path.exists("stocks.db") == False:
            stock_data.create_database()

# This section creates the user interface

        # Create Window
        self.root = Tk()
        self.root.title("Calvin: Stock Manager") #Replace with a suitable name for your program


        # Add Menubar
        self.menubar = Menu(self.root)

        # Add File Menu
        self.filemenu = Menu(self.menubar, tearoff = 0)
        self.filemenu.add_command(label = "Save", command = self.save)
        self.filemenu.add_command(label = "Load", command = self.load)
        self.menubar.add_cascade(label = "File", menu = self.filemenu)

        # Add Web Menu 
        self.webmenu = Menu(self.menubar, tearoff = 0)
        self.webmenu.add_command(label = "Scrape Data from Yahoo! Finance...", command = self.scrape_web_data)
        self.webmenu.add_command(label = "Import CSV from Yahoo! Finance...", command = self.importCSV_web_data)
        self.menubar.add_cascade(label = "Web", menu = self.webmenu)

        # Add Chart Menu
        self.chartmenu = Menu(self.menubar, tearoff = 0)
        self.chartmenu.add_command(label = "Show Chart", command = self.display_chart)
        self.menubar.add_cascade(label = "Chart", menu = self.chartmenu)

        # Add menus to window       
        self.root.config(menu = self.menubar)

        # Add heading information
        self.headingLabel = Label(self.root, text = "Select a Stock", font = ("Times New Roman", 14))
        self.headingLabel.pack()        

        # Add stock list
        self.stockList = Listbox(self.root, width = 20)
        self.stockList.pack(side = LEFT, fill = Y)
        self.stockList.bind("<<ListboxSelect>>", self.update_data)
        
        # Add Tabs
        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill = BOTH, expand = True)

        # Set Up Main Tab
        self.mainTab = Frame(self.tabs)
        self.tabs.add(self.mainTab, text = "Main")
        Label(self.mainTab, text = "Symbol:").grid(row = 0, column = 0)
        self.addSymbolEntry = Entry(self.mainTab)
        self.addSymbolEntry.grid(row = 0, column = 1)
        
        Label(self.mainTab, text = "Name:").grid(row = 1, column = 0)
        self.addNameEntry = Entry(self.mainTab)
        self.addNameEntry.grid(row = 1, column = 1)
        
        Label(self.mainTab, text = "Shares:").grid(row = 2, column = 0)
        self.addSharesEntry = Entry(self.mainTab)
        self.addSharesEntry.grid(row = 2, column = 1)
        
        Button(self.mainTab, text = "Add Stock", command = self.add_stock).grid(row = 3, column = 0, columnspan = 2)
        
        Label(self.mainTab, text = "Update Shares:").grid(row = 4, column = 0)
        self.updateSharesEntry = Entry(self.mainTab)
        self.updateSharesEntry.grid(row = 4, column = 1)
        
        Button(self.mainTab, text = "Buy Shares", command = self.buy_shares).grid(row = 5, column = 0)
        Button(self.mainTab, text = "Sell Shares", command = self.sell_shares).grid(row = 5, column = 1)
        Button(self.mainTab, text = "Delete Shares", command = self.delete_stock).grid(row = 6, column = 0, columnspan = 2)

        # Setup History Tab
        self.historyTab = Frame(self.tabs)
        self.tabs.add(self.historyTab, text = "History")
        
        self.dailyDataList = Text(self.historyTab, width = 50)
        self.dailyDataList.pack(fill = BOTH, expand = True)
        
        # Setup Report Tab
        self.reportTab = Frame(self.tabs)
        self.tabs.add(self.reportTab, text = "Report")
        
        self.stockReport = Text(self.reportTab, width = 50)
        self.stockReport.pack(fill = BOTH, expand = True)   

        ## Call MainLoop
        self.root.mainloop()

# This section provides the functionality

    # Load stocks and history from database.
    def load(self):
        self.stockList.delete(0,END)
        stock_data.load_stock_data(self.stock_list)
        sortStocks(self.stock_list)
        for stock in self.stock_list:
            self.stockList.insert(END,stock.symbol)
        messagebox.showinfo("Load Data","Data Loaded")

    # Save stocks and history to database.
    def save(self):
        stock_data.save_stock_data(self.stock_list)
        messagebox.showinfo("Save Data","Data Saved")

    # Refresh history and report tabs
    def update_data(self, evt):
        self.display_stock_data()

    # Display stock price and volume history.
    def display_stock_data(self):
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                self.headingLabel['text'] = stock.name + " - " + str(stock.shares) + " Shares"
                self.dailyDataList.delete("1.0",END)
                self.stockReport.delete("1.0",END)
                self.dailyDataList.insert(END,"- Date -   - Price -   - Volume -\n")
                self.dailyDataList.insert(END,"=================================\n")
                for daily_data in stock.DataList:
                    row = daily_data.date.strftime("%m/%d/%y") + "   " +  '${:0,.2f}'.format(daily_data.close) + "   " + str(daily_data.volume) + "\n"
                    self.dailyDataList.insert(END,row)

                #display report
                if len(stock.DataList) > 0:
                    first_price = stock.DataList[0].close
                    last_price = stock.DataList[-1].close
                    gain_loss = (last_price - first_price) * stock.shares
                    self.stockReport.insert(END, stock.name + " Report\n")
                    self.stockReport.insert(END, "================================\n")
                    self.stockReport.insert(END, "Shares: " + str(stock.shares) + "\n")
                    self.stockReport.insert(END, "Starting Price: $" + str(round(first_price, 2)) + "\n")
                    self.stockReport.insert(END, "Current Price: $" + str(round(last_price, 2)) + "\n")
                    self.stockReport.insert(END, "Gain/Loss: $" + str(round(gain_loss, 2)) + "\n")
    
    # Add new stock to track.
    def add_stock(self):
        new_stock = Stock(self.addSymbolEntry.get(),self.addNameEntry.get(),float(str(self.addSharesEntry.get())))
        self.stock_list.append(new_stock)
        self.stockList.insert(END,self.addSymbolEntry.get())
        self.addSymbolEntry.delete(0,END)
        self.addNameEntry.delete(0,END)
        self.addSharesEntry.delete(0,END)

    # Buy shares of stock.
    def buy_shares(self):
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                stock.buy(float(self.updateSharesEntry.get()))
                self.headingLabel['text'] = stock.name + " - " + str(stock.shares) + " Shares"
        messagebox.showinfo("Buy Shares","Shares Purchased")
        self.updateSharesEntry.delete(0,END)

    # Sell shares of stock.
    def sell_shares(self):
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                stock.sell(float(self.updateSharesEntry.get()))
                self.headingLabel['text'] = stock.name + " - " + str(stock.shares) + " Shares"
        messagebox.showinfo("Sell Shares","Shares Sold")
        self.updateSharesEntry.delete(0,END)

    # Remove stock and all history from being tracked.
    def delete_stock(self):
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                self.stock_list.remove(stock)
                break
        selected = self.stockList.curselection()
        self.stockList.delete(selected)
        self.headingLabel['text'] = "Select a Stock"
        messagebox.showinfo("Delete Stock", symbol + " deleted successfully.")

    # Get data from web scraping.
    def scrape_web_data(self):
        dateFrom = simpledialog.askstring("Starting Date","Enter Starting Date (m/dd/yy)")
        dateTo = simpledialog.askstring("Ending Date","Enter Ending Date (m/dd/yy")
        try:
            stock_data.retrieve_stock_web(dateFrom,dateTo,self.stock_list)
        except:
            messagebox.showerror("Cannot Get Data from Web","Check Path for Chrome Driver")
            return
        self.display_stock_data()
        messagebox.showinfo("Get Data From Web","Data Retrieved")

    # Import CSV stock history file.
    def importCSV_web_data(self):
        symbol = self.stockList.get(self.stockList.curselection())
        filename = filedialog.askopenfilename(title="Select " + symbol + " File to Import",filetypes=[('Yahoo Finance! CSV','*.csv')])
        if filename != "":
            stock_data.import_stock_web_csv(self.stock_list,symbol,filename)
            self.display_stock_data()
            messagebox.showinfo("Import Complete",symbol + "Import Complete")   
    
    # Display stock price chart.
    def display_chart(self):
        symbol = self.stockList.get(self.stockList.curselection())
        display_stock_chart(self.stock_list,symbol)


def main():
        app = StockApp()
        

if __name__ == "__main__":
    # execute only if run as a script
    main()