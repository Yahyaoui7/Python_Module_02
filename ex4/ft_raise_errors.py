"""Demonstrates raising custom errors when """
"""invalid plant conditions are detected."""


def check_plant_health(plant_name, water_level, sunlight_hours):
    """Check plant health and raise errors for invalid conditions."""
    if not plant_name:
        raise ValueError("Plant name cannot be empty!")

    if water_level < 1:
        raise ValueError(f"Water level {water_level} is too low (min 1)")
    if water_level > 10:
        raise ValueError(f"Water level {water_level} is too high (max 10)")

    if sunlight_hours < 2:
        raise ValueError(f"Sunlight hours {sunlight_hours} is too low (min 2)")
    if sunlight_hours > 12:
        msg = f"Sunlight hours {sunlight_hours} is too high (max 12)"
        raise ValueError(msg)

    return f"Plant '{plant_name}' is healthy!"


def test_plant_checks():
    """Test plant health checks with valid and invalid inputs."""
    print("=== Garden Plant Health Checker ===\n")

    try:
        print("Testing good values...")
        print(check_plant_health("tomato", 5, 8))
    except ValueError as e:
        print(f"Error: {e}")

    try:
        print("\nTesting empty plant name...")
        print(check_plant_health("", 5, 8))
    except ValueError as e:
        print(f"Error: {e}")

    try:
        print("\nTesting bad water level...")
        print(check_plant_health("lettuce", 15, 8))
    except ValueError as e:
        print(f"Error: {e}")

    try:
        print("\nTesting bad sunlight hours...")
        print(check_plant_health("carrot", 5, 0))
    except ValueError as e:
        print(f"Error: {e}")

    print("\nAll error raising tests completed!")


test_plant_checks()
