import requests
import json

def fetch_agmarknet_data(commodity, state, district):
    """
    Fetches and validates agricultural data from a hypothetical Agmarknet API endpoint.
    
    This script includes:
    - A 'User-Agent' header to avoid being blocked.
    - Robust error handling for network issues and bad responses (like 404 Not Found).
    - Validation to ensure the data structure is what we expect.
    """
    
    # IMPORTANT: This URL is a placeholder. You must find the correct API endpoint
    # from the official Agmarknet portal. It might look different.
    api_url = "https://api.agmarknet.gov.in/v1/data"

    # Set parameters for the API request
    params = {
        'commodity': commodity,
        'state': state,
        'district': district
    }

    # **Crucial Step**: Add headers to mimic a web browser. Many APIs block
    # requests without a valid User-Agent. This helps prevent "Not Found" errors.
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    print(f"🔍 Fetching data for {commodity} in {district}, {state}...")

    try:
        # Send the GET request with a timeout to prevent it from hanging forever
        response = requests.get(api_url, params=params, headers=headers, timeout=10)

        # This will automatically raise an error for bad status codes (4xx or 5xx)
        response.raise_for_status()

    except requests.exceptions.HTTPError as err:
        if response.status_code == 404:
            print("❌ Error 404: Not Found.")
            print("   This could mean:")
            print("   - No data exists for the selected crop/market on this day.")
            print("   - You have a typo in the commodity, state, or district name.")
            print("   - The API endpoint URL is incorrect.")
        else:
            print(f"❌ HTTP error occurred: {err} (Status code: {response.status_code})")
        return None
        
    except requests.exceptions.RequestException as err:
        print(f"❌ A network error occurred: {err}")
        return None

    try:
        # Try to parse the JSON data
        data = response.json()
    except json.JSONDecodeError:
        print("❌ Failed to decode JSON. The API might be down or returned invalid data.")
        return None

    # --- Data Validation and Processing ---
    # Assume the records are in a list called 'records'
    records = data.get('records')

    if not records:
        print("✅ Request successful, but no records were found for your query.")
        return []

    print(f"🎉 Success! Found {len(records)} record(s).\n")
    
    processed_data = []
    for record in records:
        # Validate that the keys we need exist in the record
        crop_name = record.get('commodity')
        city = record.get('market')
        price = record.get('modal_price')
        date = record.get('arrival_date')

        if all([crop_name, city, price, date]):
            print("---------------------------------")
            print(f"  Crop: {crop_name}")
            print(f"  City/Market: {city}")
            print(f"  Price (per Quintal): ₹{price}")
            print(f"  Date: {date}")
            processed_data.append(record)
        else:
            print("---------------------------------")
            print("⚠️ Found a record with missing data. Skipping.")

    return processed_data


# --- Example of how to run the script ---
if __name__ == "__main__":
    # Change these values to test with different data
    fetch_agmarknet_data(commodity="Wheat", state="Punjab", district="Amritsar")