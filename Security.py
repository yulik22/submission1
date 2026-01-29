class Security:
    def __init__(self, name, symbol, current_price):
        self.name = name          
        self.symbol = symbol      
        self.current_price = current_price 

    def get_info(self):
        return f"{self.name} ({self.symbol}): ${self.current_price}"

class Stock(Security):
    def __init__(self, name, symbol, current_price, sector):
        super().__init__(name, symbol, current_price)
        self.sector = sector 

    def calculate_dividend(self, percentage):
        return self.current_price * (percentage / 100)

class Bond(Security):
    def __init__(self, name, symbol, current_price, interest_rate):
        super().__init__(name, symbol, current_price)
        self.interest_rate = interest_rate 

    def project_yield(self, years):
        return self.current_price * (1 + self.interest_rate) ** years

class Option(Security):
    def __init__(self, name, symbol, current_price, expiration_date):
        super().__init__(name, symbol, current_price)
        self.expiration_date = expiration_date 

    def is_expired(self, current_date):
        return current_date > self.expiration_date