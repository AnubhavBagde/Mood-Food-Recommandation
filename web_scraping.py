from bs4 import BeautifulSoup
import requests
import pandas as pd
import time
def get_all_recipe_links(base_url):
    links = set()
    next_page = base_url
    
    while next_page:
        print("Scraping:", next_page)
        html = requests.get(next_page).text
        soup = BeautifulSoup(html, "html.parser")

        # Extract all <a> tags linking to recipes
        for a in soup.find_all("a", href=True):
            href = a["href"]
            if "recipe" in href and href.startswith("https://hebbarskitchen.com"):
                links.add(href)
        
        # Find next page (pagination)
        next_button = soup.find("a", class_="next")
        next_page = next_button["href"] if next_button else None

    return list(links)
# Collect from the main recipe category
recipe_links = get_all_recipe_links("https://hebbarskitchen.com/recipes/")
print("Total Recipes Found:", len(recipe_links))

def parse_recipe(url):
    print("Parsing:", url)
    html = requests.get(url).text
    soup = BeautifulSoup(html, "html.parser")

    # Dish name
    title = soup.find("h1", class_="entry-title")
    title = title.text.strip() if title else "Unknown"

    # Tags
    tags = [t.text.strip() for t in soup.find_all("a", rel="tag")]

    # Cuisine detection from tags
    cuisines = [t for t in tags if "indian" in t.lower() or "punjabi" in t.lower() or "south" in t.lower()]

    # Ingredients (multiple patterns)
    ingredients = []
    for selector in [
        ("ul", "mv-create-ingredients"),
        ("div", "mv-create-ingredients"),
        ("div", "wprm-recipe-ingredients")
    ]:
        section = soup.find(selector[0], class_=selector[1])
        if section:
            ingredients = [li.text.strip() for li in section.find_all("li")]
            break

    # Instructions (multiple patterns)
    steps = []
    for selector in [
        ("ol", "mv-create-instructions"),
        ("div", "wprm-recipe-instructions")
    ]:
        section = soup.find(selector[0], class_=selector[1])
        if section:
            steps = [li.text.strip() for li in section.find_all("li")]
            break

    return {
        "title": title,
        "tags": tags,
        "cuisine": cuisines,
        "ingredients": ingredients,
        "steps": steps,
        "url": url
    }


data = []

for link in recipe_links:
    try:
        recipe_data = parse_recipe(link)
        data.append(recipe_data)
        time.sleep(1)  # polite delay to avoid blocking
    except Exception as e:
        print("Error parsing:", link, e)

df = pd.DataFrame(data)
df.to_csv("indian_dishes_hebbars.csv", index=False)

print("Saved all recipes to indian_dishes_hebbars.csv")