"""Check if the given temperature is valid for plants and handle errors."""


def check_temperature(temp_str):
    """Validate a temperature value for plants."""
    try:
        number = int(temp_str)
    except ValueError:
        raise ValueError(f" '{temp_str}' is not a valid number")

    if number < 0:
        raise ValueError(f"{number}°C is too cold for plants (min 0°C)")

    if number > 40:
        raise ValueError(f"{number}°C is too hot for plants (max 40°C)")

    print(f"Temperature {number}°C is perfect for plants!")
    return number


def test_temperature_input():
    """Test the temperature checker with valid and invalid inputs."""
    print("=== Garden Temperature Checker ===\n")

    tests = ["25", "abc", "100", "-50"]

    for value in tests:
        print(f"Testing temperature: {value}")
        try:
            _ = check_temperature(value)
        except ValueError as e:
            print(f"Error: {e}")
        print()

    print("All tests completed - program didn't crash!")


test_temperature_input()
