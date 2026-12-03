# Duplicate Detection and Removal Microservice

A REST API that identifies and removes duplicate strings
from a list while preserving the original order.

## Setup

```bash
uv venv --python 3.12 --managed-python
source .venv/bin/activate
uv pip install -r requirements.txt
python app.py
```

The service runs at http://127.0.0.1:5003.

## Communication Contract

The microservice communicates using HTTP POST requests
with JSON request and response bodies.

### Detect Duplicates

Endpoint: POST /duplicates/detect

Example request:

```json
{
  "items": ["School", "Work", "School"]
}
```

Example response (HTTP 200):

```json
{
  "duplicates": [
    {
      "item": "School",
      "count": 2
    }
  ]
}
```

If no duplicates exist, an empty duplicates list is returned.

### Remove Duplicates

Endpoint: POST /duplicates/remove

Example request:

```json
{
  "items": ["School", "Work", "School"]
}
```

Example response (HTTP 200):

```json
{
  "items": ["School", "Work"],
  "removed_count": 1
}
```

## Error Handling

Invalid requests return HTTP 400.

```json
{
  "error": "Invalid request"
}
```

The items field must contain a list of strings.

## Implementation Details

- Matching is exact and case-sensitive.
- The first occurrence of each item is preserved.
- Original item order is maintained.
- Empty lists are accepted.
- The service does not modify persistent storage.
- CORS permits requests from local development port 8000.

## Testing

The following functional tests passed:

- Duplicate detection
- Duplicate removal
- Case-sensitive matching
- Invalid input handling