import requests

URL = "http://127.0.0.1:5003/duplicates/remove"
TOTAL_TESTS = 20

PAYLOAD = {
    "items": ["School", "Work", "School", "school", "Work", "Gym"]
}

EXPECTED = {
    "items": ["School", "Work", "school", "Gym"],
    "removed_count": 2
}


def send_request():
    response = requests.post(URL, json=PAYLOAD, timeout=10)
    response.raise_for_status()
    return response.json()


def run_tests():
    passed = 0
    for _ in range(TOTAL_TESTS):
        if send_request() == EXPECTED:
            passed += 1
    return passed


if __name__ == "__main__":
    passed = run_tests()

    print("=== RELIABILITY TEST RESULTS ===")
    print(f"Successful requests: {passed}/{TOTAL_TESTS}")
    print(f"Reliability: {passed / TOTAL_TESTS * 100:.2f}%")
    print("PASS" if passed == TOTAL_TESTS else "FAIL")