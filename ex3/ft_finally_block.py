print("=== Garden Watering System ===")

def water_plants(plant_list):
    print("Opening watering system")

    try:
        for plant in plant_list:
            if plant is None:
                raise ValueError("Cannot water None - invalid plant!")
            print(f"Watering {plant}")
    except ValueError as e:
        print("Error:", e)
    finally:
        print("Closing watering system (cleanup)")

def test_watering_system():
    print("\nTesting normal watering...")
    good_plants = ["tomato", "lettuce", "carrots"]

    water_plants(good_plants)
    print("Watering completed successfully!")

    print("\nTesting with error...")
    bad_plants = ["tomato", None, "carrots"]

    water_plants(bad_plants)
    print("\nCleanup always happens, even with errors!")

test_watering_system()
