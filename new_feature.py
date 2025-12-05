def calculate_power(base, exponent):
    return base ** exponent

def is_even(number):
    return number % 2 == 0

# Example usage
if __name__ == "__main__":
    # Test calculate_power function
    power_result = calculate_power(2, 3)
    print(f"2^3 = {power_result}")
    
    # Test is_even function
    print(f"Is 4 even? {is_even(4)}")
    print(f"Is 7 even? {is_even(7)}")