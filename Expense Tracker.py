
import datetime 
import csv 


#CORE
#ADD EXPENSES; Amount, Date, Description, category
#CATEGORIES- Predefined+ ability to create custom ones
#VIEW/LIST- Chronological list with filtering
#TOTALS AND SUMMARIES- Total spent
#EDIT AND DELETE- Edit and delete expenses
#SEARCH- Search for expenses by description, category, or date


class category():
    def __init__(self,name, description = ""):
        self.name = name
        self.description = description
        self.icon = "" 
        
    def __str__(self):
        return f"{self.name!r};{self.description}"
    
    def __repr__(self):
        return f"{self.name!r},{self.icon!r}:{self.description!r}"  
    
    #def set_category(self,type):
       # self.type = type
    
        
    
   
    

class Expense():
    def __init__(self, amount, date, description, category):
        self.description=description
        #self.name= name
        self.category = category
        self.amount = amount
        self.date = date
        #self.type=type
        #self.icon = " "
    
    def __str__(self):
        return f"{self.date}-{self.category}:{self.description!r}"
    
    def __repr__(self):
        return f"{self.date}-{self.category}-{self.amount}, {self.description!r})"
    
    

class ExpenseTracker():
    def __init__(self, name, description = "", expenses =None):
        self.name=name
        self.description=description
        self.expenses=expenses if expenses is not None else []
        
    def load_from_csv(self,CS, category):
        with open(CS, mode='r', newline='', encoding='utf-8') as cs: 
            reader = csv.DictReader(cs)
            for row in reader:
                date = row["date"]
                amount = float(row["amount"])
                description = row["description"]
                cat_name = row["category"]
                for e in category:
                    if e.name.lower()==cat_name.lower():
                        E=Expense(amount, date, description,e)
                        self.expenses.append(E)
                        break

        
        
        
        
    def add_expense(self, expense):
        self.expenses.append(expense)  
        
        
    def get_expense(self):
        return self.expenses
      
          
    def get_total(self):
        total = 0
        if self.expenses is None:
            return 0
        else:
            for e in self.expenses:
                total+=e.amount
        return total
    
    def list_expenses(self):
        for e in self.expenses:
            print(e)
        return self.expenses
    
    def del_expense(self,elem):
        if elem in self.expenses:
            self.expenses.remove(elem)
        return self.expenses
    
    def Search_expense(self,description):
        Search=[]
        for e in self.expenses:
            if e.description == description:
                Search.append(e)
        return Search
    
    def Search_by_category(self, category):
        Search_results = []
        for elem in self.expenses:
            if elem.category.name.lower()== category.lower():
                Search_results.append(elem)
        return Search_results
    
    def Search_by_date(self,date):
        Search_results=[]
        for d in self.expenses:
            if d.date==date:
                Search_results.append(d)
        return Search_results
    
        
        
    
    
    
    
    
    
    
    
food = category("Food", "Meals and groceries")
transport = category("Transport")

e1 = Expense(12.50, "2025-12-18", "Lunch", food)
e2 = Expense(45.00, "2025-12-19", "Taxi", transport)
e3 = Expense(8.75, "2025-12-19", "Coffee", food)

tracker = ExpenseTracker("My Personal Tracker")

tracker.add_expense(e1)
tracker.add_expense(e2)
tracker.add_expense(e3)

tracker.load_from_csv("CS.csv", [food, transport])
tracker.list_expenses()
print(tracker.get_total())

#print(tracker.get_total())
#print(tracker.list_expenses())
    

        
        
    
            
    
    
        

    
    
        
    
    
    
        
        
        