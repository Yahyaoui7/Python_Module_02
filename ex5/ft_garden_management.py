"""Simple garden management system demonstrating robust error handling."""


class GardenError(Exception):
    """Base exception for all garden-related errors."""


class PlantError(GardenError):
    """Exception raised for plant-related problems."""


class WaterError(GardenError):
    """Exception raised for watering-related problems."""


class GardenManager:
    """Manage plants and garden operations with safe error handling."""

    def __init__(self):
        """Initialize an empty garden and a default water tank level."""
        self.plants = []
        self.water_tank = 10

    def add_plant(self, plant_name):
        """Add a plant to the garden, raising PlantError for invalid names."""
        if not plant_name:
            raise PlantError("Plant name cannot be empty!")
        self.plants.append(plant_name)
        return f"Added {plant_name} successfully"

    def water_plants(self):
        """Water all plants, always closing the watering system (finally)."""
        try:
            if not self.plants:
                raise PlantError("No plants to water!")

            if self.water_tank <= 0:
                raise WaterError("Not enough water in tank")

            for plant in self.plants:
                if plant is None or plant == "":
                    raise PlantError("Invalid plant in garden list!")
                print(f"Watering {plant} - success")
                self.water_tank -= 1
                if self.water_tank < 0:
                    raise WaterError("Not enough water in tank")

        finally:
            print("Closing watering system (cleanup)")

    def check_plant_health(self, plant_name, water_level, sunlight_hours):
        """Validate plant health inputs and raise PlantError when invalid."""
        if not plant_name:
            raise PlantError("Plant name cannot be empty!")

        if water_level < 1:
            raise PlantError(f"Water level {water_level} is too low (min 1)")
        if water_level > 10:
            raise PlantError(f"Water level {water_level} is too high (max 10)")

        if sunlight_hours < 2:
            msg = f"Sunlight hours {sunlight_hours} is too low (min 2)"
            raise PlantError(msg)
        if sunlight_hours > 12:
            msg = f"Sunlight hours {sunlight_hours} is too high (max 12)"
            raise PlantError(msg)
        msg1 = f"{plant_name}: healthy (water:"
        msg2 = f"{water_level}, sun: {sunlight_hours})"

        return msg1 + msg2


def test_garden_management():
    """Run a full demo of the garden management system without crashing."""
    print("=== Garden Management System ===\n")

    manager = GardenManager()

    print("Adding plants to garden...")
    try:
        print(manager.add_plant("tomato"))
        print(manager.add_plant("lettuce"))
        print(manager.add_plant(""))
    except PlantError as e:
        print(f"Error adding plant: {e}\n")

    print("Watering plants...")
    try:
        print("Opening watering system")
        manager.water_plants()
    except GardenError as e:
        print(f"Error watering plants: {e}")
    print()

    print("Checking plant health...")
    try:
        print(manager.check_plant_health("tomato", 5, 8))
        print(manager.check_plant_health("lettuce", 15, 8))
    except PlantError as e:
        print(f"Error checking lettuce: {e}")
    print()

    print("Testing error recovery...")
    try:
        manager.water_tank = 0
        manager.water_plants()
    except GardenError as e:
        print(f"Caught GardenError: {e}")
        print("System recovered and continuing...")

    print()

    print("Garden management system test complete!")


test_garden_management()
