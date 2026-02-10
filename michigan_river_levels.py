#!/usr/bin/env python3
"""
Michigan River Water Levels
Fetches and displays current water levels for rivers in Michigan using USGS Water Services API
"""

import requests
import json
from datetime import datetime
from typing import List, Dict, Optional

class MichiganRiverMonitor:
    """Fetches and displays water levels for Michigan rivers"""
    
    def __init__(self):
        self.base_url = "https://waterservices.usgs.gov/nwis/iv/"
        self.state_code = "MI"  # Michigan
        
    def fetch_river_data(self, parameter_code: str = "00065") -> Optional[Dict]:
        """
        Fetch river data from USGS API
        
        Args:
            parameter_code: USGS parameter code
                00065 = Gage height (feet)
                00060 = Discharge (cubic feet per second)
        
        Returns:
            JSON response from API or None if error
        """
        params = {
            'format': 'json',
            'stateCd': self.state_code,
            'parameterCd': parameter_code,
            'siteStatus': 'active'
        }
        
        try:
            response = requests.get(self.base_url, params=params, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching data: {e}")
            return None
    
    def parse_site_data(self, data: Dict) -> List[Dict]:
        """
        Parse USGS JSON response into readable format
        
        Returns:
            List of dictionaries containing site information
        """
        sites = []
        
        if not data or 'value' not in data:
            return sites
        
        time_series = data['value'].get('timeSeries', [])
        
        for series in time_series:
            try:
                site_info = series['sourceInfo']
                site_name = site_info['siteName']
                site_code = site_info['siteCode'][0]['value']
                
                # Get location info
                geo_location = site_info.get('geoLocation', {}).get('geogLocation', {})
                latitude = geo_location.get('latitude', 'N/A')
                longitude = geo_location.get('longitude', 'N/A')
                
                # Get the most recent value
                values = series.get('values', [{}])[0].get('value', [])
                if values:
                    latest_value = values[-1]
                    water_level = latest_value.get('value', 'N/A')
                    timestamp = latest_value.get('dateTime', 'N/A')
                    
                    # Get variable info (units, description)
                    variable = series.get('variable', {})
                    unit = variable.get('unit', {}).get('unitCode', '')
                    variable_name = variable.get('variableDescription', 'Unknown')
                    
                    sites.append({
                        'name': site_name,
                        'code': site_code,
                        'latitude': latitude,
                        'longitude': longitude,
                        'water_level': water_level,
                        'unit': unit,
                        'variable': variable_name,
                        'timestamp': timestamp
                    })
            except (KeyError, IndexError) as e:
                # Skip sites with incomplete data
                continue
        
        return sites
    
    def format_timestamp(self, timestamp_str: str) -> str:
        """Convert ISO timestamp to readable format"""
        try:
            dt = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
            return dt.strftime('%Y-%m-%d %I:%M %p')
        except:
            return timestamp_str
    
    def display_results(self, sites: List[Dict]):
        """Display river data in a formatted table"""
        if not sites:
            print("No data available for Michigan rivers.")
            return
        
        print(f"\n{'='*100}")
        print(f"MICHIGAN RIVER WATER LEVELS")
        print(f"Total Sites: {len(sites)}")
        print(f"{'='*100}\n")
        
        for i, site in enumerate(sites, 1):
            print(f"{i}. {site['name']}")
            print(f"   Site Code: {site['code']}")
            print(f"   Location: {site['latitude']}, {site['longitude']}")
            print(f"   {site['variable']}: {site['water_level']} {site['unit']}")
            print(f"   Last Updated: {self.format_timestamp(site['timestamp'])}")
            print(f"   {'-'*95}\n")
    
    def save_to_file(self, sites: List[Dict], filename: str = 'michigan_rivers.json'):
        """Save river data to JSON file"""
        with open(filename, 'w') as f:
            json.dump(sites, f, indent=2)
        print(f"Data saved to {filename}")
    
    def run(self):
        """Main execution method"""
        print("Fetching Michigan river water levels from USGS...")
        print("This may take a moment...\n")
        
        # Fetch gage height data
        data = self.fetch_river_data(parameter_code='00065')
        
        if data:
            sites = self.parse_site_data(data)
            self.display_results(sites)
            
            # Ask user if they want to save the data
            save = input("Would you like to save this data to a JSON file? (y/n): ")
            if save.lower() == 'y':
                self.save_to_file(sites)
        else:
            print("Failed to retrieve data from USGS.")


def main():
    """Entry point for the script"""
    monitor = MichiganRiverMonitor()
    monitor.run()


if __name__ == "__main__":
    main()
