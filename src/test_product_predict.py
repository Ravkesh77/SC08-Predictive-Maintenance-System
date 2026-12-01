
from product_predict import predict_machine_failure

# Valid machine sensor data
valid_data = {
    "Air temperature [K]": 300,
    "Process temperature [K]": 310,
    "Rotational speed [rpm]": 1500,
    "Torque [Nm]": 40,
    "Tool wear [min]": 100,
    "Type": "M"
}

def run_test(test_name, test_data):
    try:
        predict_machine_failure(test_data)
        print(test_name + ": FAIL - Invalid input accepted")
    except ValueError as error:
        print(test_name + ": PASS -", error)

print("SC08 Automated Input Validation Tests")
print("--------------------------------------")

# Test 1: Missing field
missing_data = valid_data.copy()
del missing_data["Torque [Nm]"]
run_test("Missing field", missing_data)

# Test 2: Invalid machine type
invalid_type = valid_data.copy()
invalid_type["Type"] = "X"
run_test("Invalid machine type", invalid_type)

# Test 3: Out-of-range temperature
invalid_temperature = valid_data.copy()
invalid_temperature["Air temperature [K]"] = 290
run_test("Out-of-range temperature", invalid_temperature)
