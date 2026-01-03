"""Demonstrates custom garden-related exceptions"""
"""using inheritance and raise."""


class GardenError(Exception):
    """Base exception for all garden-related errors."""


class PlantError(GardenError):
    """Exception raised for plant-related problems."""


class WaterError(GardenError):
    """Exception raised for watering-related problems."""


def fun_PlantError():
    """Simulate a plant-related problem by raising a PlantError."""

    raise PlantError("Caught PlantError: The tomato plant is wilting!")


def fun_WaterError():
    """Simulate a watering-related problem by raising a WaterError."""
    raise WaterError("Caught WaterError: Not enough water in the tank!")


def test_custom_errors():
    """Test custom garden errors and demonstrate inheritance."""
    print("=== Custom Garden Errors Demo ===\n")

    try:
        print("Testing PlantError...")
        fun_PlantError()
    except PlantError as e:
        print(f"{e}\n")

    try:
        print("Testing WaterError...")
        fun_WaterError()
    except WaterError as e:
        print(f"{e}\n")

    print("Testing catching all garden errors...")
    for fun in (fun_PlantError, fun_WaterError):
        try:
            fun()
        except GardenError as e:
            print(f"{e}")

    print()
    print("All custom error types work correctly!")


test_custom_errors()
