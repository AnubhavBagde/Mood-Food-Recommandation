import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE = "https://www.archanaskitchen.com"


# --------------------------------------------------------------
# 1. Find ALL valid recipe URLs (skips category pages)
# --------------------------------------------------------------
def get_all_recipe_links(start_url):
    print("Collecting recipe URLs...")
    html = requests.get(start_url).text
    soup = BeautifulSoup(html, "html.parser")

    recipe_urls = set()

    # Recipe links always contain "/recipes/" and end with ".html"
    for a in soup.find_all("a", href=True):
        href = a["href"]

        # Convert relative -> absolute
        if href.startswith("/"):
            href = BASE + href

        # Real recipe pages always follow this pattern:
        if "/recipes/" in href and href.endswith(".html"):
            recipe_urls.add(href)

    print(f"Found {len(recipe_urls)} recipes.")
    return list(recipe_urls)


# --------------------------------------------------------------
# 2. Extract information from one recipe page
# --------------------------------------------------------------
def parse_recipe(url):
    print(f"Scraping: {url}")
    try:
        soup = BeautifulSoup(requests.get(url).text, "html.parser")
    except:
        return None

    title = soup.find("h1").text.strip() if soup.find("h1") else "Unknown"

    # Tags
    tags = [t.text.strip() for t in soup.find_all("a", {"itemprop": "recipeCategory"})]

    # Ingredients
    ingredients_block = soup.find("div", class_="ingredients")
    if ingredients_block:
        ingredients = [li.text.strip() for li in ingredients_block.find_all("li")]
    else:
        ingredients = ["Not found"]

    # Instructions
    steps_block = soup.find("div", class_="instructions")
    if steps_block:
        steps = [p.text.strip() for p in steps_block.find_all(["p", "li"])]
    else:
        steps = ["Not found"]

    return {
        "title": title,
        "url": url,
        "tags": ", ".join(tags),
        "ingredients": "; ".join(ingredients),
        "steps": " | ".join(steps)
    }


# --------------------------------------------------------------
# 3. Crawl and save CSV
# --------------------------------------------------------------
def scrape_archanas_kitchen(start_url="https://www.archanaskitchen.com/recipes", outfile="archana_recipes.csv"):
    recipe_links = get_all_recipe_links(start_url)

    all_data = []

    for url in recipe_links:
        data = parse_recipe(url)
        if data:
            all_data.append(data)
        time.sleep(1)

    df = pd.DataFrame(all_data)
    df.to_csv(outfile, index=False)
    print("Saved:", outfile)


scrape_archanas_kitchen()
