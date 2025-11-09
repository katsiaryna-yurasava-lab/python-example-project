# Python Example Project - Airport Gap API Tests

A project for testing Airport Gap API using Python and pytest.

## Description

This project contains automated tests for the Airport Gap API (https://airportgap.com) that verify:
- Retrieving the list of airports
- Calculating distance between airports
- Presence of specific airports in the API response

## Requirements

- Python 3.7+
- pip

## Installation

1. Clone the repository or download the project

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Project Structure

```
python-example-project/
├── config.py                      # Project configuration (BASE_URL)
├── pytest.ini                     # Pytest configuration
├── requirements.txt               # Project dependencies
├── README.md                      # Project documentation
├── fixtures/                      # Fixture files
│   └── expected_airports.json    # Expected airports for tests
├── services/                      # API service classes
│   ├── __init__.py               # Package initialization
│   └── airport_api.py           # AirportAPI service class
└── tests/                         # Tests
    ├── test_airports.py          # Tests for /airports endpoint
    └── test_airport_distance.py  # Tests for /airports/distance endpoint
```

## Running Tests

### Run all tests
```bash
pytest tests/ -v
```

### Run specific test file
```bash
pytest tests/test_airports.py -v
pytest tests/test_airport_distance.py -v
```

### Run specific test
```bash
pytest tests/test_airports.py::test_get_airports -v
pytest tests/test_airport_distance.py::test_airport_distance -v
```

### Run with verbose output
```bash
pytest tests/ -v -s
```

### Run tests with Allure reporting

1. Run tests with Allure plugin:
```bash
pytest tests/ --alluredir=allure-results
```

2. Generate and open Allure report:
```bash
allure generate allure-results -o allure-report --clean
allure open allure-report
```

**Note**: You need to install Allure commandline tool separately. See [Allure installation guide](https://docs.qameta.io/allure/#_installing_a_commandline) for details.

Alternatively, you can use the Allure Docker image:
```bash
# Generate report
allure generate allure-results -o allure-report --clean

# Serve report (if you have Docker)
docker run -p 5050:5050 -v %cd%/allure-report:/app/report -v %cd%/allure-results:/app/results frankescobar/allure-docker-service
```

## Test Description

### tests/test_airports.py

#### `test_get_airports()`
- **Endpoint**: `GET /airports`
- **Checks**:
  - Response status code: 200 OK
  - Number of returned airports: 30

#### `test_airports_contain_expected_airports()`
- **Endpoint**: `GET /airports`
- **Checks**:
  - Response status code: 200 OK
  - Presence of expected airports from fixture in API response
  - Expected airports: "Akureyri Airport", "St. Anthony Airport", "CFB Bagotville"

### tests/test_airport_distance.py

#### `test_airport_distance()`
- **Endpoint**: `POST /airports/distance`
- **Parameters**: from=KIX, to=NRT
- **Checks**:
  - Response status code: 200 OK
  - Distance between airports KIX and NRT is more than 400 kilometers

## Configuration

The API base URL is configured in `config.py`:
```python
BASE_URL = "https://airportgap.com/api"
```

To change the base URL, edit the `config.py` file.

## Services

The `services/airport_api.py` module contains the `AirportAPI` class that provides methods for interacting with the Airport Gap API:

```python
from services import AirportAPI

# Create API instance
api = AirportAPI()

# Get all airports
response = api.get_all_airports()
airports = response.json()

# Calculate distance between airports
response = api.get_all_airports_distance('KIX', 'NRT')
distance_data = response.json()
```

## Fixtures

The `fixtures/expected_airports.json` file contains a list of airports that should be present in the API response:
```json
[
  "Akureyri Airport",
  "St. Anthony Airport",
  "CFB Bagotville"
]
```

## Dependencies

- **pytest** (>=7.0.0) - Testing framework
- **requests** (>=2.28.0) - HTTP library for making requests
- **allure-pytest** (>=2.13.0) - Allure reporting plugin for pytest

## API Documentation

Airport Gap API documentation is available at: https://airportgap.com/docs

## Notes

- API returns a maximum of 30 airports per page (pagination)
- Rate limit: 100 requests per minute
- Tests use public endpoints that do not require authentication

## License

This project is created for educational purposes.

