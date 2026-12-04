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
options = input("What would you like to do?: "\
    "                A: Buy Stock" \
    "                B: Sell Stock" \
    "                C: Display Portfolio" \
    "                D: Calculate Portfolio Value" )                          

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
        if selection_buy == 'A':
            stock_list.append(JSEstocks[0])
        if selection_buy == 'B': 
            stock_list.append(JSEstocks[1])
        if selection_buy == 'C': 
            stock_list.append(JSEstocks[2])
        elif selection_buy == int:
            print('Invalid attempt. Choose only A, B or C')
        else:
            print('Invalid attempt. Choose only A, B or C')
        return


    def remove_stock():
        if selection_sell == 'A':
            stock_list.remove(JSEstocks[0])
        if selection_sell == 'B': 
            stock_list.remove(JSEstocks[1])
        if selection_sell == 'C': 
            stock_list.remove(JSEstocks[2])
        elif selection_buy == int:
            print('Invalid attempt. Choose only A, B or C')
        else:
            print('Invalid attempt. Choose only A, B or C')
        return

    def display_portfolio():
        print(JSEstocks)

    def calculate_portfolio_value():
        pass

    def find_stock():
        pass

class Investor(Portfolio):
    investor1 = "Talente"
    account_number1 = 1234567890
    cash_balance1 = 10000

    investor2 = "Qiniso"
    account_number2 = 1234567899
    cash_balance2 = 10000
    # define portfolio object

    def deposit():
        pass

    def buy_stock():
        pass

    def sell_stock():
        pass

    def display_account():
        pass

Stock_instance = Stock()
DiscoveryLtd = Stock_instance('DSY', 'Discovery Ltd', DiscoveryLtd_price, ) # quantity
Naspers = Stock_instance('NSP', 'Naspers', Naspers_price, ) #quantity
FirstRand = Stock_instance('FSR', 'FirstRand', FirstRand_price, ) #quantity)


Portfolio_instance = Portfolio()
portfolio_name1 = Portfolio_instance("Talente's Portfolio")
portfolio_name2 = Portfolio_instance("Qiniso's Portfolio")
