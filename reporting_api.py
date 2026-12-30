import csv
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs


# Load invoice data
def load_data():
    with open("practice-data.csv", "r", newline="") as file:
        return list(csv.DictReader(file))


# Generate customer-wise summary
def generate_summary(data):
    summary = {}

    for row in data:
        customer = row["customer_code"]

        quantity = int(row["quantity"])
        unit_price = float(row["unit_price"])
        tax_rate = float(row["tax_rate"])

        amount = quantity * unit_price
        tax = amount * tax_rate / 100
        total = amount + tax

        if customer not in summary:
            summary[customer] = {
                "total_invoices": 0,
                "total_amount": 0
            }

        summary[customer]["total_invoices"] += 1
        summary[customer]["total_amount"] += total

    return summary


# API request handler
class ReportingAPI(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

        self.wfile.write(
            json.dumps(data, indent=4).encode()
        )

    def do_GET(self):

        parsed_url = urlparse(self.path)

        if parsed_url.path != "/summary":
            self.send_json(404, {
                "error": "Endpoint not found"
            })
            return

        params = parse_qs(parsed_url.query, keep_blank_values=True)

        if "customer_code" in params:
            customer = params["customer_code"][0]

            if not customer.strip():
                self.send_json(400, {
                    "error": "Customer code cannot be empty"
                })
                return
        else:
            customer = None

        try:
            data = load_data()
            summary = generate_summary(data)

            if customer:
                if customer not in summary:
                    self.send_json(404, {
                        "error": "Customer not found"
                    })
                    return

                result = {
                    customer: summary[customer]
                }
            else:
                result = summary

            self.send_json(200, {
                "status": "success",
                "data": result
            })

        except (ValueError, KeyError, OSError):
            self.send_json(500, {
                "error": "Unable to process invoice data"
            })


# Start API server
if __name__ == "__main__":

    server = HTTPServer(
        ("localhost", 8001),
        ReportingAPI
    )

    print("Reporting API is running!")
    print("Open: http://localhost:8001/summary")

    server.serve_forever()