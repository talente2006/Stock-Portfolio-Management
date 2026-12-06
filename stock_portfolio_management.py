import numpy as np

DiscoveryLtd_price = np.random.normal(loc = 200, scale = 10, size = 1)
Naspers_price = np.random.normal(loc = 220, scale = 10, size = 1)
FirstRand_price = np.random.normal(loc = 190, scale = 10, size = 1)

selection_buy = input("Select Stock: " \
    "                              A: DSY Discovery Ltd" \
    "                              B: NSP Naspers" \
    "                              C: FSR FirstRand")

selection_sell = input("Select Stock: " \
    "                              A: DSY Discovery Ltd" \
    "                              B: NSP Naspers" \
    "                              C: FSR FirstRand")

selection_add = input("Select the stock you would like to add to your portfolio: " \
    "                                           A: DSY Discovery Ltd" \
    "                                           B: NSP Naspers" \
    "                                           C: FSR FirstRand")

selection_remove = input("Select the stock you would like to remove from your portfolio: " \
    "                                           A: DSY Discovery Ltd" \
    "                                           B: NSP Naspers" \
    "                                           C: FSR FirstRand")

options = input("What would you like to do?: "\
    "                A: Buy Stock" \
    "                B: Sell Stock" \
    "                C: Display Portfolio" \
    "                D: Add Stock" \
    "                E: Remove Stock"\              
    "                F: Calculate Portfolio Value" \
    "                G: Deposit cash")    


stock_list = []
JSEstocks = ["Discovery Ltd (DSY)", "Naspers (NPN)", "FirstRand (FSR)"]


class Stock:
    def __init__(self, ticker, company_name, price, quantity):
        self.ticker = ticker
        self.company_name = company_name
        self.price = price
        self.quantity = quantity
    
    def display_info():
        pass

    def calculate_value():
        pass

    def update_price():
        pass

class Portfolio:

    def __init__(self, portfolio_name, Stock):
        self.portfolio_name = portfolio_name
        self.Stock = Stock
    
    def add_stock():
        if selection_add == 'A':
            stock_list.append(JSEstocks[0])
        if selection_add == 'B': 
            stock_list.append(JSEstocks[1])
        if selection_add == 'C': 
            stock_list.append(JSEstocks[2])
        elif selection_add == int:
            print('Invalid attempt. Choose only A, B or C')
        else:
            print('Invalid attempt. Choose only A, B or C')
        return


    def remove_stock():
        if selection_remove == 'A':
            stock_list.remove(JSEstocks[0])
        if selection_remove == 'B': 
            stock_list.remove(JSEstocks[1])
        if selection_remove == 'C': 
            stock_list.remove(JSEstocks[2])
        elif selection_remove == int:
            print('Invalid attempt. Choose only A, B or C')
        else:
            print('Invalid attempt. Choose only A, B or C')
        return

    def display_portfolio():
        print(JSEstocks) #will add other information like prices, etc, later

    def calculate_portfolio_value():
        pass

    def find_stock():
        pass

class Investor(Portfolio):
    
    def __init__(self, investor, account_number, cash_balance):
        self.investor = investor
        self. account_number = account_number
        self.cash_balance = cash_balance

    def deposit(self, deposit_amount):
        if options == 'G':
            deposit_amount = int("Enter deposit amount")
            print("Enter deposit amount: ")
            print("Your new cash balance is: ", self.cash_balance + deposit_amount)
        return("Thank you.")

    def buy_stock(self):
        if selection_buy == 'A':
            stock_list = stock_list.append(JSEstocks[0])
            self.cash_balance = self.cash_balance - DiscoveryLtd_price
            return("Your new cash balance is:", self.cash_balance)
            
        if selection_buy == 'B':
            stock_list = stock_list.append(JSEstocks[1])
            self.cash_balance = self.cash_balance - Naspers_price
            return("Your new cash balance is:", self.cash_balance)
        
        if selection_buy == 'C':
            stock_list = stock_list.append(JSEstocks[2])
            self.cash_balance = self.cash_balance - FirstRand
            return("Your new cash balance is:", self.cash_balance)

    def sell_stock(self):
        if selection_sell == 'A':
            stock_list = stock_list.remove(JSEstocks[0])
            self.cash_balance = self.cash_balance + DiscoveryLtd_price
            return("Your new cash balance is:", self.cash_balance)
        
        if selection_buy == 'B':
            stock_list = stock_list.remove
            self.cash_balance = self.cash_balance + Naspers_price
            return("Your new cash balance is:", self.cash_balance)
        
        if selection_buy == 'C':
            stock_list = stock_list.append(JSEstocks[2])
            self.cash_balance = self.cash_balance + FirstRand
            return("Your new cash balance is:", self.cash_balance)

    def display_account():
        pass

Stock_instance = Stock()
DiscoveryLtd = Stock_instance('DSY', 'Discovery Ltd', DiscoveryLtd_price, ) # quantity
Naspers = Stock_instance('NSP', 'Naspers', Naspers_price, ) #quantity
FirstRand = Stock_instance('FSR', 'FirstRand', FirstRand_price, ) #quantity)


Portfolio_instance = Portfolio()
portfolio_name1 = Portfolio_instance("Talente's Portfolio")
portfolio_name2 = Portfolio_instance("Qiniso's Portfolio")
