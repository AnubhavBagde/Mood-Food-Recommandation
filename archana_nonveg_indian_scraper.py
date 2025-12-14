import requests
from bs4 import BeautifulSoup
import time
import pandas as pd

headers = {"User-Agent": "Mozilla/5.0"}

CATEGORY_URLS = {
    "chicken": "https://www.archanaskitchen.com/recipes/chicken-recipes?start={}",
    "mutton":  "https://www.archanaskitchen.com/recipes/mutton-recipes?start={}",
    "fish":    "https://www.archanaskitchen.com/recipes/fish-recipes?start={}",
    "egg":     "https://www.archanaskitchen.com/recipes/egg-recipes?start={}"
}

def get_links_from_page(url):
    html = requests.get(url, headers=headers).text
    soup = BeautifulSoup(html, "html.parser")

    links = []
    for article in soup.find_all("article", class_="item"):
        a = article.find("a")
        if a and a.get("href"):
            href = a["href"]
            if href.startswith("/"):
                href = "https://www.archanaskitchen.com" + href
            links.append(href)
    return links


def get_all_links():
    recipe_links = []

    for category, url_pattern in CATEGORY_URLS.items():
        print(f"\n🔎 Scanning {category.upper()} CATEGORY")

        for start in range(0, 300, 12):  # 25 pages (adjustable)
            url = url_pattern.format(start)
            print("Page:", url)

            links = get_links_from_page(url)
            if not links:
                break  # No more results

            recipe_links.extend(links)
            time.sleep(1)

    return list(set(recipe_links))  # unique links


def parse_recipe(url):
    print("Parsing:", url)
    html = requests.get(url, headers=headers).text
    soup = BeautifulSoup(html, "html.parser")

    title = soup.find("h1").text.strip() if soup.find("h1") else ""

    # tags
    tags_section = soup.find("dd", {"class": "recipetags"})
    tags = [a.text.strip() for a in tags_section.find_all("a")] if tags_section else []

    # cuisine
    cuisine_section = soup.find("dd", itemprop="recipeCuisine")
    cuisine = cuisine_section.text.strip() if cuisine_section else ""

    # ingredients
    ingredients_section = soup.find("div", itemprop="recipeIngredient")
    ingredients = [li.text.strip() for li in ingredients_section.find_all("li")] if ingredients_section else []

    return {
        "title": title,
        "url": url,
        "tags": tags,
        "cuisine": cuisine,
        "ingredients": ingredients
    }


all_links = get_all_links()
print("\nTotal recipe links found:", len(all_links))

data = []
for link in all_links:
    try:
        data.append(parse_recipe(link))
        time.sleep(0.5)
    except:
        pass

df = pd.DataFrame(data)
df.to_csv("nonveg_indian_archana.csv", index=False)
print("\nSaved: nonveg_indian_archana.csv")