
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Step 1: Website URL
url = "https://en.wikipedia.org/wiki/List_of_countries_by_population_(United_Nations)"

# Step 2: Send request to website
headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)

# Step 3: Check website connection
if response.status_code == 200:

    print("Website connected successfully!")

    # Step 4: Read webpage using BeautifulSoup
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 5: Print website title
    if soup.title:
        print("Page Title:", soup.title.text)

    # Step 6: Find all HTML tables
    tables = soup.find_all("table")

    print("\nTotal tables found:", len(tables))

    # Step 7: Extract table information
    for i, table in enumerate(tables):

        print(f"\nTable {i + 1}")
        print(table.get_text(separator=" | ", strip=True)[:500])

    # Step 8: Convert HTML tables into DataFrames
    dataframes = pd.read_html(response.text)

    print("\nTotal DataFrames extracted:", len(dataframes))

    # Step 9: Save the first table as CSV
    if dataframes:
        dataframes[0].to_csv("population_data.csv", index=False)
        print("\nFirst table saved as population_data.csv")

else:
    print("Website connection failed!")
