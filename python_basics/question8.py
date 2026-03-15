import json
import csv

INPUT_FILE = "sales.json"
OUTPUT_FILE = "sales_output.csv"

rows = []
customer_totals = {}

try:
    with open(INPUT_FILE, "r") as f:
        data = json.load(f)

    orders = data.get("orders", [])

    for order in orders:

        order_id = order.get("order_id", "N/A")
        customer = order.get("customer", {})
        customer_name = customer.get("name", "Unknown")

        address = order.get("shipping_address", "N/A")

        country_code = "US"

        items = order.get("items", [])

        order_total = 0
        total_items = 0

        for item in items:

            price = float(item.get("price", 0))
            qty = int(item.get("quantity", 0))

            order_total += price * qty
            total_items += qty

        discount = 0
        if order_total > 100:
            discount = order_total * 0.10

        shipping_cost = total_items * 5

        final_total = order_total - discount + shipping_cost

        customer_totals[customer_name] = customer_totals.get(customer_name, 0) + final_total

        for item in items:

            product_name = item.get("name", "Unknown")
            price = float(item.get("price", 0))
            qty = int(item.get("quantity", 0))

            total_value = price * qty

            rows.append([
                order_id,
                customer_name,
                product_name,
                price,
                qty,
                round(total_value,2),
                round(discount,2),
                shipping_cost,
                round(final_total,2),
                address,
                country_code
            ])

except Exception as e:
    print("Error reading JSON:", e)

rows.sort(key=lambda x: customer_totals[x[1]], reverse=True)

headers = [
    "Order ID",
    "Customer Name",
    "Product Name",
    "Product Price",
    "Quantity Purchased",
    "Total Value",
    "Discount",
    "Shipping Cost",
    "Final Total",
    "Shipping Address",
    "Country Code"
]

with open(OUTPUT_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    writer.writerows(rows)

print("CSV file generated:", OUTPUT_FILE)