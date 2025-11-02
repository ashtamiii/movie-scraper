import requests
from bs4 import BeautifulSoup
import pandas as pd

print("🎬 Starting IMDb Top 250 Scraper...")

# IMDb Top 250 URL
url = "https://www.imdb.com/chart/top"

# Browser headers to avoid blocking
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36"
}

# Fetch IMDb page
response = requests.get(url, headers=headers)

if response.status_code != 200:
    print("❌ Failed to fetch IMDb page. Please check your connection or URL.")
else:
    print("✅ IMDb page fetched successfully!")

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract all movies
    movies = soup.select("li.ipc-metadata-list-summary-item")

    movie_list = []
    for movie in movies:
        title_tag = movie.select_one("h3.ipc-title__text")
        rating_tag = movie.select_one("span.ipc-rating-star--imdb")

        if title_tag:
            title_text = title_tag.text.strip()
            # Split rank and name
            parts = title_text.split(". ", 1)
            rank = parts[0] if len(parts) > 1 else ""
            name = parts[1] if len(parts) > 1 else title_text
        else:
            rank = name = "N/A"

        # Extract year
        year_tag = movie.select_one("span.sc-b189961a-8")
        year = year_tag.text.strip("()") if year_tag else "N/A"

        # Extract rating
        rating = rating_tag.text.strip() if rating_tag else "N/A"

        movie_list.append({
            "Rank": rank,
            "Title": name,
            "Year": year,
            "IMDb Rating": rating
        })

    # Create DataFrame and save CSV
    df = pd.DataFrame(movie_list)
    df.to_csv("imdb_top_250.csv", index=False, encoding="utf-8-sig")

    print(f"\n✅ Successfully scraped {len(df)} movies!")
    print("📁 Data saved to 'imdb_top_250.csv'")

    # Show top 10 movies
    print("\n🎥 Top 10 Movies from IMDb Top 250:\n")
    print(df.head(10).to_string(index=False))
