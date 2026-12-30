# SWYNEX Reporting API

## Project Overview
This project was developed as part of the SWYNEX Python Developer Internship.

The Reporting API generates customer-wise invoice summaries using Python.

## Objectives
- Generate customer-wise invoice summaries.
- Calculate total invoices for each customer.
- Calculate total invoice amounts including tax.
- Handle invalid customer requests.
- Validate empty customer codes.

## Technologies Used
- Python 3
- CSV
- JSON
- HTTP Server
- VS Code

## Input Files
- practice-data.csv
- data-dictionary.csv
- mock-input.json
- validation-template.csv

## Features
1. Displays summaries for all customers.
2. Displays individual customer reports.
3. Returns 404 error for invalid customers.
4. Returns 400 error for empty customer codes.

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

```bash
python reporting_api.py
```

4. Open the browser and visit:

http://localhost:8001/summary

## Validation
Four test cases were performed successfully:
- All customer summary.
- Individual customer summary.
- Invalid customer request.
- Empty customer code request.

## Limitations
- This is a local practice API.
- It uses a CSV file as its data source.
- It is designed for demonstration and learning purposes.

## Author
Raj Mahant

Python Developer Internship – SWYNEX