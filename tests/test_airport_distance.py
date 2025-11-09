import os
import sys
import requests

# Add parent directory to path to import config
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from config import BASE_URL


def test_airport_distance():
    """
    Test that calculates the distance between KIX and NRT airports
    and verifies the response code is OK and distance is more than 400 kilometers.
    """
    endpoint = f"{BASE_URL}/airports/distance"
    
    # Prepare the request data
    data = {
        "from": "KIX",
        "to": "NRT"
    }
    
    # Make POST request
    response = requests.post(endpoint, data=data)
    
    # Check that response code is OK (200)
    assert response.status_code == 200, f"Expected status code 200, but got {response.status_code}"
    
    # Parse JSON response
    response_json = response.json()
    
    # Extract distance in kilometers from the response
    # Based on API docs, the structure is: data.attributes.kilometers
    kilometers = response_json["data"]["attributes"]["kilometers"]
    
    # Check that distance is more than 400 kilometers
    assert kilometers > 400, f"Expected distance to be more than 400 km, but got {kilometers} km"
    
    # Optional: Print the distance for debugging
    print(f"Distance between KIX and NRT: {kilometers} kilometers")

