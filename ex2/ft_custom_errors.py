print("=== Custom Garden Errors Demo ===")

class GardenError(Exception):
    pass

class PlantError(GardenError):
    def __init__(self):
        super().__init__("The tomato plant is wilting!")

class WaterError(GardenError):
    def __init__(self):
        super().__init__("Not enough water in the tank!")

def check_plant():
    raise PlantError()

def check_water():
    raise WaterError()


print("\nTesting PlantError...")
try:
    check_plant()
except PlantError as e:
    print("Caught PlantError:", e)

print("\nTesting WaterError...")
try:
    check_water()
except WaterError as e:
    print("Caught WaterError:", e)

print("\nTesting catching all garden errors...")
try:
    check_plant()
except GardenError as e:
    print("Caught a garden error:", e)

try:
    check_water()
except GardenError as e:
    print("Caught a garden error:", e)

print("\nAll custom error types work correctly!")

