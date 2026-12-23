# Sales Report Automator

Upload a CSV or Excel sales file and get revenue by product and grand total automatically. No manual Excel calculations.

## Example Output
Rice: 15000

Beans: 9000

Garri: 12500

Grand Total: 36500

## Features
- Reads CSV and Excel (.xlsx) files
- Groups repeated products and calculates revenue (price x quantity)
- Skips bad rows instead of crashing
- Streamlit version for non-technical users

## Tech Stack
Python, Pandas, OpenPyXL, Streamlit

## How to Run
pip install -r requirements.txt
python sales_automator.py
