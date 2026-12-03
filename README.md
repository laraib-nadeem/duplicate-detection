# Duplicate Detection and Removal

## Communication Contract

### Microservice

Duplicate Detection and Removal

### How to Request Data

The microservice accepts HTTP POST requests at:

`http://127.0.0.1:5003/duplicates/detect`

`http://127.0.0.1:5003/duplicates/remove`

Send a JSON object containing:

- `items`: A list of strings to check for duplicates.

Matching is exact and case-sensitive.

Example request to detect duplicates:

```python
import requests

payload = {
    "items": ["School", "Work", "School", "Groceries"]
}

response = requests.post(
    "http://127.0.0.1:5003/duplicates/detect",
    json=payload,
    timeout=10
)
```

Example request to remove duplicates:

```python
response = requests.post(
    "http://127.0.0.1:5003/duplicates/remove",
    json=payload,
    timeout=10
)
```

### How to Receive Data

The detection endpoint returns JSON containing a
`duplicates` list.

Each duplicate contains:

- `item`: The duplicated string.
- `count`: The total number of occurrences.

Example successful detection response:

```json
{
    "duplicates": [
        {"item": "School", "count": 2}
    ]
}
```

Example code to receive the detection response:

```python
if response.status_code == 200:
    duplicates = response.json()["duplicates"]
    for duplicate in duplicates:
        print(duplicate["item"], duplicate["count"])
else:
    print("Request failed:", response.status_code)
```

The removal endpoint returns JSON containing:

- `items`: The list after duplicates are removed.
- `removed_count`: The number of duplicate entries removed.

Example successful removal response:

```json
{
    "items": ["School", "Work", "Groceries"],
    "removed_count": 1
}
```

Example code to receive the removal response:

```python
if response.status_code == 200:
    data = response.json()
    print(data["items"])
    print(data["removed_count"])
else:
    print("Request failed:", response.status_code)
```

Invalid request data returns HTTP 400 with an error message.

### Accuracy Requirement

The microservice must achieve 100% accuracy across
100 test cases for both duplicate detection and
duplicate removal.

The accuracy test verifies occurrence counts,
duplicate removal, case-sensitive matching, and
preservation of the original item order.

### Accuracy Test Results

| Operation | Tests Passed | Accuracy |
|-----------|--------------|----------|
| Duplicate Detection | 100/100 | 100% |
| Duplicate Removal | 100/100 | 100% |
| Total | 200/200 | 100% |

All 200 accuracy checks passed.

The test includes six predefined edge cases and
94 reproducible randomized test cases.

To reproduce the results, run the microservice
and execute the following in a separate terminal:

    python test_accuracy.py

## UML Sequence Diagram

```mermaid
sequenceDiagram
    participant A as Main Program
    participant B as Duplicate Detection Microservice

    alt Detect Duplicates
        A->>B: POST /duplicates/detect (items)
        B->>B: Validate request
        B->>B: Count item occurrences
        B-->>A: JSON (duplicates)
    else Remove Duplicates
        A->>B: POST /duplicates/remove (items)
        B->>B: Validate request
        B->>B: Remove repeated items
        B-->>A: JSON (items, removed_count)
    end
```

## Setup

```bash
uv venv --python 3.12 --managed-python
source .venv/bin/activate
uv pip install -r requirements.txt
python app.py
```