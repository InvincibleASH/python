import requests
import time
import logging

urls = [
    "http://www.example.com/nonexistentpage",
    "http://httpstat.us/404",
    "http://httpstat.us/500",
    "https://www.google.com/"
]

# Configure logging
logging.basicConfig(
    filename="uptime_monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def check_urls():
    for url in urls:
        try:
            response = requests.get(url, timeout=5)
            status_code = response.status_code

            print(f"{url} → Status Code: {status_code}")

            # Detect 4xx and 5xx errors
            if 400 <= status_code < 500:
                message = f"CLIENT ERROR detected at {url} → {status_code}"
                print(message)
                logging.warning(message)

            elif 500 <= status_code < 600:
                message = f"SERVER ERROR detected at {url} → {status_code}"
                print(message)
                logging.error(message)

            else:
                logging.info(f"{url} is UP → {status_code}")

        except requests.exceptions.RequestException as e:
            error_message = f"{url} → Connection Error: {e}"
            print(error_message)
            logging.error(error_message)
while True:
    print("\nChecking URLs...\n")
    check_urls()
    time.sleep(10)