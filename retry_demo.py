from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type
)

import requests


@retry(
    stop=stop_after_attempt(4),
    wait=wait_exponential(
        multiplier=1,
        min=1,
        max=8
    ),
    retry=retry_if_exception_type(
        requests.exceptions.RequestException
    ),
    reraise=True
)
def get_inventory():

    print("Trying to contact warehouse API...")

    response = requests.get(
        "http://127.0.0.1:9999/inventory",
        timeout=5
    )

    response.raise_for_status()

    return response.json()


try:

    inventory = get_inventory()

    print("\nRequest successful.")
    print("Product ID:", inventory["product_id"])
    print("Product:", inventory["product_name"])
    print("Quantity:", inventory["quantity"])

except requests.exceptions.RequestException as error:

    print("\nWarehouse API could not be reached.")
    print("All retry attempts were exhausted.")
    print("Error:", error)
