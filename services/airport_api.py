"""
Airport API service class for interacting with Airport Gap API.
"""

import requests
import sys
import os

# Add parent directory to path to import config
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from config import BASE_URL


class AirportAPI:
    """
    Service class for interacting with Airport Gap API.
    
    Provides methods to:
    - Get all airports
    - Calculate distance between airports
    """
    
    def __init__(self, session=None):
        """
        Initialize AirportAPI.
        
        Args:
            session: Optional requests.Session object for connection pooling.
                    If not provided, a new session will be created for each request.
        """
        self.session = session if session else requests
        self.base_url = BASE_URL
    
    def get_all_airports(self):
        """
        Get all airports from the API.
        
        Returns:
            requests.Response: Response object from the GET request to /airports
        """
        url = f"{self.base_url}/airports"
        return self.session.get(url)
    
    def get_all_airports_distance(self, from_airport, to_airport):
        """
        Calculate distance between two airports.
        
        Args:
            from_airport (str): IATA code of the departure airport (e.g., 'KIX')
            to_airport (str): IATA code of the destination airport (e.g., 'NRT')
        
        Returns:
            requests.Response: Response object from the POST request to /airports/distance
        """
        url = f"{self.base_url}/airports/distance"
        data = {
            "from": from_airport,
            "to": to_airport
        }
        return self.session.post(url, data=data)

