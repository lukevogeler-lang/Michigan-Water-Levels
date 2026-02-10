# Michigan River Water Levels Monitor

A Python application that fetches and displays real-time water levels for all rivers in Michigan using the USGS Water Services API.

## Features

- Fetches current gage height data for all active USGS monitoring sites in Michigan
- Displays river names, locations, water levels, and last update times
- Option to save data to JSON file for further analysis
- Easy-to-read formatted output

## Requirements

- Python 3.6 or higher
- Internet connection

## Installation

1. Install the required dependency:
```bash
pip install -r requirements.txt
```

Or install directly:
```bash
pip install requests
```

## Usage

Run the script:
```bash
python michigan_river_levels.py
```

The script will:
1. Fetch current data from USGS Water Services
2. Display all Michigan river monitoring sites with their current water levels
3. Ask if you want to save the data to a JSON file

## Output Example

```
==================================================================================================
MICHIGAN RIVER WATER LEVELS
Total Sites: 150
==================================================================================================

1. GRAND RIVER AT GRAND RAPIDS, MI
   Site Code: 04119000
   Location: 42.9634, -85.6772
   Gage height, feet: 3.45 ft
   Last Updated: 2024-02-10 02:30 PM
   ----------------------------------------------------------------------------------------

2. DETROIT RIVER AT DETROIT, MI
   Site Code: 04165710
   Location: 42.3289, -83.0972
   Gage height, feet: 574.82 ft
   Last Updated: 2024-02-10 02:15 PM
   ----------------------------------------------------------------------------------------
```

## Data Source

This application uses the USGS Water Services API:
- API Documentation: https://waterservices.usgs.gov/rest/
- Data is updated in real-time by USGS monitoring stations
- Parameter Code 00065: Gage height (water level in feet)

## Customization

You can modify the script to fetch different parameters:
- Change `parameter_code='00065'` to:
  - `00060` for discharge (cubic feet per second)
  - `00010` for water temperature
  - See USGS parameter codes for more options

## Notes

- The script fetches data for all active USGS monitoring sites in Michigan
- Some sites may have incomplete or missing data
- Network timeout is set to 30 seconds
- Data is provided by the U.S. Geological Survey

## License

This script is provided as-is for educational and monitoring purposes.
