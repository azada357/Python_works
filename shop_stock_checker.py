#Shop Stock Checker
#Task 1
products = [ {"name": "Notebook", "category": "Stationery", "stock": 3, "target": 10}, {"name": "Pen", "category": "Stationery", "stock": 8, "target": 8}, {"name": "Soap", "category": "Household", "stock": 0, "target": 4}, {"name": "Rice", "category": "Food", "stock": 6, "target": 5}, {"name": "Tea", "category": "Food", "stock": 2, "target": 6}]
print("Stock Checker")
print(f"The amount of existent product is {len(products)}")

total_stock = 0
for product in products:
   total_stock += product["stock"]
print(total_stock)
#Output
#task 1 & 2
#C:\Users\jafar\PycharmProjects\Python_works\.venv\Scripts\python.exe C:\Users\jafar\PycharmProjects\Python_works\shop_stock_checker.py
#Stock Checker
#5
#19
#Task 3 & 4
product_in_store = []

for product in products:
     product_in_store.append(product["category"])
store_product = set(product_in_store)
print(len(store_product))
#Output
#task 3
#{'Food', 'Household', 'Stationery'}


#task 4
restock = 0
restock_name =[]
print("RESTOCK LIST")
for product in products:
    unit_needed = product["target"] - product["stock"]
    if unit_needed >0:
        name= (product["name"])
        restock_name.append(name)
        print(name)
        print(unit_needed)
        unit_needed+restock
        restock += unit_needed
print("products to restock:", len(restock_name))
print("Units to order", restock)
    #Output
#C:\Users\jafar\PycharmProjects\Python_works\.venv\Scripts\python.exe C:\Users\jafar\PycharmProjects\Python_works\shop_stock_checker.py
#Stock Checker
#The amount of existent product is 5
#19
#3
#RESTOCK LIST
#Notebook
#7
#Soap
#4
#Tea
#4
#products to restock: 3
#Units to order 15


















