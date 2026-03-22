print("=== Garden Management System ===")

class GardenError(Exception):
    pass

class PlantError(GardenError):
    pass

class WaterError(GardenError):
    pass

class GardenManager:
    def __init__(self):
        self.plant = []

    def add_plant(self, plant_name):
        try:
            if not plant_name:
                raise PlantError("Plant name cannot be empty!")

            self.plant.append(plant_name)
            print(f"Added {plant_name} successfully")
        except PlantError as e:
            print("Error adding plant:", e)

    def water_plants(self):
        print("Opening watering system")

        try:
            for plant in self.plant:
                print(f"Watering {plant} - success")

        except WaterError as e:
            print("Caught GardenError:", e)

        finally:
            print("Closing watering system (cleanup)")

    def check_health(self, plant, water, sun):
        try:
            if water > 10:
                    raise ValueError(f"Water level {water} is too high (max 10)")
            if sun < 2:
                raise ValueError(f"Sunlight hours {sun} is too low (min 2)")

            print(f"{plant}: healthy (water: {water}, sun: {sun})")

        except ValueError as e:
            print(f"Error checking {plant}:", e)

def test_garden_management():

    garden = GardenManager()

    print("\nAdding plants to garden...")
    garden.add_plant("tomato")
    garden.add_plant("lettuce")
    garden.add_plant("")

    print("\nWatering plants...")
    garden.water_plants()

    print("\nChecking plant health...")
    garden.check_health("tomato", 5, 8)
    garden.check_health("lettuce", 15, 8)

    print("\nTesting error recovery...")
    try:
        raise WaterError("Not enough water in tank")
    except GardenError as e:
        print("Caught GardenError", e)
        print("System recovered and continuing...")

    print("\nGarden management system test complete!")

test_garden_management()






