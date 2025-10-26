import requests
import pandas as pd

def fetch_ffe():
    # FFE Open Data API Example
    url = "https://api.opendata.ffe.de/opendata"
    params = {"id_opendata": 52, "internal_id_1": 75}
    resp = requests.get(url, params=params)
    try:
        data = resp.json()
    except Exception:
        print("Response is not JSON:", resp.text)
        return
    print("RAW API RESPONSE:", data)  # Always inspect this output!

    # Try the most common expected structures:
    if isinstance(data, list):
        df = pd.DataFrame(data)
    elif 'result' in data:
        df = pd.DataFrame(data['result'])
    elif 'data' in data:
        df = pd.DataFrame(data['data'])
    else:
        print("Unknown format, see above.")
        return
    df.to_csv("ffe_energy.csv", index=False)
    print("ffe_energy.csv saved.")

def fetch_destatis():
    # Destatis GENESIS API example
    url = "https://www-genesis.destatis.de/genesisWS/rest/2020/data/table"
    params = {"username": "guest", "password": "guest", "name": "61241-0001"}
    resp = requests.get(url, params=params)
    print("Destatis raw response:", resp.text)  # For now, just check if fetch worked

def fetch_umwelt():
    # Umweltbundesamt: Page scraping example
    page = requests.get("https://www.umweltbundesamt.de/en/data/environmental-indicators/indicator-energy-consumption-in-manufacturing")
    with open("umwelt_page.html", "w", encoding="utf-8") as f:
        f.write(page.text)
    print("Umweltbundesamt page saved for analysis/modeling.")

if __name__ == "__main__":
    fetch_ffe()
    fetch_destatis()
    fetch_umwelt()
