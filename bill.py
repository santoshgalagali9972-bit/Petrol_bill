fuel_type=input("Enter fuel Type: ")
litres=int(input("Enter Litres: "))
price=int(input("Enter price per litres: "))

if fuel_type=="Petrol":
    litres= litres * 0.40
else:
    litres="no add ethanol"

total = litres * price

total_up= total+litres

print("Fuel Type: ",fuel_type)
print("Litres: ",litres)
print("Price Per litres: ",price)
print("Total cost: ",total)
print("Total cost with ethanol: ",total_up)