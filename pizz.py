# START
# Input Section
# INPUT pizza_size
#INPUT number_of_toppings
#INPUT delivery_distance

# Check for pizza size 
## IF pizza_size != 'small' AND pizza_size != 'large'
#### PRINT 'Invalid Pizza Size'
#### END IF

# Validate number of toppings
## IF number_of_toppings < 0
### PRINT'Invalid Number Of Toppings'
### END IF

# Validate delivery distance
## IF delivery_distance < 0 
### PRINT 'Invalid Delivery Distance'
### END IF

# Calculate base price
## IF pizza_size == 'small' 
### base_price = 8
###  ELSE
#### base_price = 12
## END IF

# Calculate topping cost
## topping_cost = number_of_toppings * 1

# Calculate delivery fee
## IF delivery_distance == 0 
##  delivery_fee = 0
### ELSE 
### IF delivery_distance <= 5
### deliver_fee = 2
### ELSE 
### delivery_fee = 2 + (delivery_distance - 5) * 1
### END IF

# Calculate total cost
## total_cost = base_price + topping_cost + delivery_fee

# OUTPUT 
## PRINT f'Total cost: ${total_cost}'

# END




# Step 1: Get user inputs
# By converting inputs to the correct data types 
pizza_size = input("Enter pizza size (small/large): ").lower()
num_toppings = int(input("Enter number of toppings: "))
delivery_distance = float(input("Enter delivery distance in miles: "))

# Step 2: Calculate Base Cost
# Use an if-elif statement to check the size
if pizza_size == "small":
    base_cost = 8
elif pizza_size == "large":
    base_cost = 12
else:
    # Handle invalid input by defaulting to small 
    print("Invalid size entered. Defaulting to Small")
    base_cost = 8

# Step 3: Calculate Topping Cost
topping_cost = num_toppings * 1

# Step 4: Calculate Delivery Fee
if delivery_distance == 0:
    delivery_fee = 0
elif delivery_distance <= 5:
    delivery_fee = 2
else:
    # $2 base fee + $1 for every mile beyond the first 5 miles
    extra_miles = delivery_distance - 5
    delivery_fee = 2 + (extra_miles * 1)

# Step 5: Calculate Total Cost
total_cost = base_cost + topping_cost + delivery_fee

# Step 6: Display Result
# Using an f-string for the output
print(f"\nOrder Summary")
print(f"Pizza Size: {pizza_size.capitalize()}")
print(f"Toppings: {num_toppings}")
print(f"Delivery Distance: {delivery_distance} miles")
print(f"Total Cost: ${total_cost:.2f}")