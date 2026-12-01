# Simple Regression Test

def check_result(test_name, expected, actual):
    print("\nTest:", test_name)
    print("Expected:", expected)
    print("Actual:", actual)

    if expected == actual:
        print("PASS: Results match.")
    else:
        print("FAIL: Regression detected!")


# Test 1: Simulate an incorrect result
check_result("T-101 ticket status", "open", "closed")

# Test 2: Check a correct result
check_result("T-102 ticket status", "closed", "closed")