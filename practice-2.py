# task A1
Customer_name = input("enter Customer name:")
total = 0
count = 0
while True:
    Product = input("Enter product name (or 'done' to finish): ")
    if Product == "done":
        break
    else:
        Price = float(input("enter Price:"))
        total+= Price
        count+=1
print(Customer_name.upper()) 
print("items:", count)
print(total, "KZT")

# task A2
discount=0
final_total =0
if total<3000:
    discount=0
    Discount_tier = "No discount"
elif total>=3000 and total<7000:
    discount = total * 0.05
    Discount_tier = "5% discount"
elif total >= 7000:
    discount = total * 0.15
    Discount_tier = "15% discount"

final_total = total - discount
print( Discount_tier)
print(discount, "KZT")
print(final_total, "KZT")

# task A3
print("Name uppercase :", Customer_name.upper()) 
print("Name lowercase :", Customer_name.lower()) 
print("Name length :", Customer_name.__len__()) 
if Customer_name.__len__()>5:
    print ('Long name')
else:
    print ('short name')
