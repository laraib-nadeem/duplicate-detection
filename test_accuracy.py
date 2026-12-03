import random
import requests

BASE_URL = "http://127.0.0.1:5003"
TOTAL_TESTS = 100

random.seed(42)


def generate_items(index):
    special_cases = [
        [],
        ["School"],
        ["School", "School", "School"],
        ["School", "school", "SCHOOL"],
        ["A", "B", "C"],
        ["", "", "A"]
    ]
    if index < len(special_cases):
        return special_cases[index]
    pool = ["School", "Work", "Food", "school", "Gym", "Study"]
    return random.choices(pool, k=random.randint(1, 100))


def expected_detection(items):
    duplicates = []
    for item in items:
        entry = {"item": item, "count": items.count(item)}
        if entry["count"] > 1 and entry not in duplicates:
            duplicates.append(entry)
    return {"duplicates": duplicates}


def expected_removal(items):
    unique = []
    for item in items:
        if item not in unique:
            unique.append(item)
    return {
        "items": unique,
        "removed_count": len(items) - len(unique)
    }


def send_request(endpoint, items):
    response = requests.post(
        f"{BASE_URL}/duplicates/{endpoint}",
        json={"items": items},
        timeout=10
    )
    response.raise_for_status()
    return response.json()


def test_detection(items):
    actual = send_request("detect", items)
    return actual == expected_detection(items)


def test_removal(items):
    actual = send_request("remove", items)
    return actual == expected_removal(items)


def run_tests():
    detected = removed = 0
    for index in range(TOTAL_TESTS):
        items = generate_items(index)
        detected += test_detection(items)
        removed += test_removal(items)
    return detected, removed


def print_result(name, passed):
    accuracy = passed / TOTAL_TESTS * 100
    print(f"{name}: {passed}/{TOTAL_TESTS}")
    print(f"Accuracy: {accuracy:.2f}%")
    print("PASS" if passed == TOTAL_TESTS else "FAIL")


if __name__ == "__main__":
    detected, removed = run_tests()

    print("\n=== ACCURACY TEST RESULTS ===\n")
    print_result("Duplicate Detection", detected)
    print()
    print_result("Duplicate Removal", removed)
    print(f"\nTotal passed: {detected + removed}/200")