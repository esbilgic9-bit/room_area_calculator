length=input("please type length: \n")
width=input("please type width: \n")
price=input("How much for one square meter: \n")
#convert type from string to float
length=float(length)
width=float(width)
price=float(price)
#calculate area by multipliying length by width
area=length*width
area=str(area)
print("the total area is : " +area)
#calculate total price by multipliying area by price 
total_price= float(area)*price
total_price=str(total_price)
print("Give the Guy : " + total_price + "$")