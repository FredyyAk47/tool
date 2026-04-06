"""This program helps sell Hardware
"""
    
from datetime import datetime
def calculate_tax(total,tax):
    return total*tax

tools={"hammer":10.45, "wrench":30.50, "saw":15.75, "level":8.00 }
total=0
recite=[ ]
tax_rate=0.06

print("Welcome to my store with all the best tools")
print("we have a hammer for $10.45, wrench for $30.50, saw for $15.75 and a level fr $8.00")
print()
while True: 
    item= input("what would you want to buy? Type done when done.")
    if item == "done":
        break
    ammount= input("how many would you like ")
    ammount=int(ammount)
    total+=tools[item] * ammount
    recite.append([item,ammount])
    print(item)
    print(total)
    

tax = calculate_tax(total,tax_rate)   
total += tax_rate

print("orderd items: ",recite)
print("tax ", tax)
print("total: ",total )