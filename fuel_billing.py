def fuel_billing():
    fuel_type = input("Enter type of fuel (Petrol or Disele): ")
    quantity = float(input("Enter quantity(in litres): "))
    price_per_litre = float(input("Enter rate per litre: "))
    front_glass_cleaning = int(input("Enter rate for front_glass_cleaning: "))

    total_fuel_cost = quantity * price_per_litre+ front_glass_cleaning

    print("\n---Fuel Billing---")
    print(f"Fuel Type: {fuel_type:}")
    print(f"Quantity: {quantity:.2f}")
    print(f"Rate per litre: {price_per_litre:.2f}")
    print(f"Cost of Front Glass Cleaning: {front_glass_cleaning:.2f}")
    print(f"Total Cost of Fuel: {total_fuel_cost:.2f}")

if __name__ == "__main__":
    fuel_billing()
    
    
