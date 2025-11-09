import json
import os
import sys
import pytest

# Add parent directory to path to import services
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from services import AirportAPI


@pytest.fixture(scope="module")
def airports_response():
    """
    Fixture that fetches all airports once before all tests in this module.
    This acts as a 'before all' setup.
    """
    api = AirportAPI()
    response = api.get_all_airports()
    return response


def test_get_airports(airports_response):
    """
    Test that fetches airports from the /airports endpoint
    and verifies the response code is OK and 30 airports are returned.
    """
    # Check that response code is OK (200)
    assert airports_response.status_code == 200, f"Expected status code 200, but got {airports_response.status_code}"
    
    # Parse JSON response
    response_json = airports_response.json()
    
    # Extract airports data array
    airports = response_json["data"]
    
    # Check that exactly 30 airports are returned
    assert len(airports) == 30, f"Expected 30 airports, but got {len(airports)}"
    
    # Optional: Print the count for debugging
    print(f"Number of airports returned: {len(airports)}")


def test_airports_contain_expected_airports(airports_response):
    """
    Test that fetches airports from the /airports endpoint
    and verifies that expected airports from fixture file are present in the response.
    """
    # Read expected airports from fixture file
    # Path goes up one level from tests/ to root, then to fixtures/
    fixture_path = os.path.join(os.path.dirname(__file__), "..", "fixtures", "expected_airports.json")
    fixture_path = os.path.normpath(fixture_path)
    with open(fixture_path, "r", encoding="utf-8") as f:
        expected_airports = json.load(f)
    
    # Check that response code is OK (200)
    assert airports_response.status_code == 200, f"Expected status code 200, but got {airports_response.status_code}"
    
    # Parse JSON response
    response_json = airports_response.json()
    
    # Extract airports data array
    airports = response_json["data"]
    
    # Extract airport names from the response
    # Structure: data[].attributes.name
    airport_names = [airport["attributes"]["name"] for airport in airports]
    
    # Check that all expected airports are present in the response
    missing_airports = []
    for expected_airport in expected_airports:
        if expected_airport not in airport_names:
            missing_airports.append(expected_airport)
    
    assert len(missing_airports) == 0, (
        f"Expected airports not found in response: {missing_airports}. "
        f"Found airports: {airport_names[:5]}..."  # Show first 5 for debugging
    )
    
    # Optional: Print found airports for debugging
    print(f"Found expected airports: {[ap for ap in expected_airports if ap in airport_names]}")

