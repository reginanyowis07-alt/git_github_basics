# input() is a function used to get user input
username = input('Reginah')

# we wrap an int() around input() to convert the text string into a number
print(int(35.88))
print(float(35))
print(str(35.82))

# char is a character
# int is a integer
# str is a string

x = 'Welcome'
print(x[3:5])

def process_temperature(temp):
    """
    Outer function that processes the temperature.
    It contains the validation and classification logic.
    """
    
    # Inner Function 1: Validates the temperature input
    def validate_temperature(t):
        if not isinstance(t, (int, float)):
            return False, "Invalid input: Must be a number."
        if t < -273.15:
            return False, "Invalid input: Below absolute zero."
        return True, "Valid"

    # Inner Function 2: Classifies the temperature using the validator
    def classify_temperature(t):
        is_valid, message = validate_temperature(t)
        
        if not is_valid:
            return message
        
        if t >= 30:
            return "Hot"
        elif t >= 15:
            return "Warm"
        elif t >= 0:
            return "Cool"
        else:
            return "Cold"

    # Call the inner classification function and return the result
    return classify_temperature(temp)

# Testing the code
print(f"Input 35: {process_temperature(35)}")       # Expected: Hot
print(f"Input 20: {process_temperature(20)}")       # Expected: Warm
print(f"Input -5: {process_temperature(-5)}")       # Expected: Cold
print(f"Input -300: {process_temperature(-300)}")   # Expected: Error (Below absolute zero)
print(f"Input 'abc': {process_temperature('abc')}") # Expected: Error (Not a number)