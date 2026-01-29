class Invoice:
    def __init__(self, invoice_id, client_name, date, items, initial_amount):
        self.client_name = client_name
        self.date = date
        self.items = items 
        self.is_paid = False
        self._invoice_id = invoice_id
        
     
        self._amount = initial_amount

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, new_amount):
        if new_amount >= 0:
            self._amount = new_amount
        else:
            print("Error: Amount cannot be negative.")

    def print_invoice_details(self):
        status = "Paid" if self.is_paid else "Not Paid"
        print(f"--- Invoice #{self._invoice_id} ---")
        print(f"Client: {self.client_name}")
        print(f"Date: {self.date}")
        print(f"Amount: {self.amount}") 
        print(f"Status: {status}")

    def mark_as_paid(self):
        if not self.is_paid:
            self.is_paid = True
            print(f"Invoice #{self._invoice_id} marked as PAID.")
        else:
            print(f"Invoice #{self._invoice_id} is already paid.")