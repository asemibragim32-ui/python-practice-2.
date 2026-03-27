name=input("Enter driver name: ")
destination=input("Eneter destination: ")
distance=float(input("Enter distance(km): "))
FuelConsuption=float(input("Enter fuel consumption (L/100km): "))
FuelPrice=float(input("Enter fuel price (KZT/L): "))

litres_needed=(distance*FuelConsuption)/100
fuel_cost=litres_needed*FuelPrice
cost_per_km=fuel_cost/distance

if distance<100:
    category="short trip"
elif 100<=distance<500:
    category="medium trip"
elif distance>=500:
    category="long trip"

#for i in range(100,450,100):
   # distance=i
    #litres_needed=(distance*FuelConsuption)/100
    ##fuel_cost=litres_needed*FuelPrice
    #print(i ," km" , "->", fuel_cost," KZT" )


#print("="*30)
#print("Driver: "+name)
#print("Destination: "+destination.upper())
#print("Distance: ", distance ," km")
#print("Fuel cost: ",fuel_cost," KZT")
#print("Category: ", category )
#print("="*30)

print("Destination uppercase: "+ destination.upper())
print("Destination lowercase: "+ destination.lower())
print("Length: ", len(destination))
print("Letter'a' count: " ,destination.lower().count("a"))






