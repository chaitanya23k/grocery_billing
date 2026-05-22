#grocery billing system

product = input("Enter your product name: ")
price = int(input("Enter your product price: "))
quantity = int(input("Enter quantity: "))

total = quantity * price
gst = total * 0.05

final_bill = total + gst

discount = final_bill/5


name = input("Your name please to enter on bill: ")

if discount > 1000:
    print("On crossing the 1000 you got 5% discount and your bill is here")

print("*****Reciept*****")

print(f'{name} your total bill is here')

print("Product: ",product)
print("Quantity: ",quantity)
print("Price: ",price)

print("Total: ",total)
print("Gst: ",gst)
print("Discount: ", discount) 
print("Final_bill: ",final_bill - discount)

print("Thank you visit again")
