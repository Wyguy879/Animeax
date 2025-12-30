from bs4 import BeatifulSoup
import re

def parse_anime_detail(html:str)-> dict:
    soup = BeatifulSoup(html, "html.parser")
    data = {}
                ## This gets the title##
    title_tag = soup.find("h2", class_ = "anime-title")
    if title_tag:
        data["title_jp"] = title_tag.text.strip()
        data["title_en"] = title_tag.get("data-english", "").strip()

  # Synopsis
    synopsis = soup.find("div", id="synopsis").get_text(strip=True)
    data["synopsis"] = synopsis
    
    ep_el = soup.find(text=re.compile(r"Episodes:")).find_next()
    if ep_el:
        data["episodes"] = int(ep_el.text.strip())

         # Genres
    genres_section = soup.find("div", class_="genres")
    data["genres"] = [g.text.strip() for g in genres_section.find_all("a")] if genres_section else []

     # Rating (if available)
    rating_tag = soup.find(text=re.compile(r"Rating:")).find_next()
    if rating_tag:
        data["rating"] = float(rating_tag.text.strip())

    return data

def parse_search_results(html: str) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    rows = soup.select("table.search-results > tbody > tr")
    results = []

    for row in rows:
        # Each row has columns: id, title, type, year, status
        cols = row.find_all("td")
        if len(cols) < 5:
            continue

        anime_id = int(cols[0].text.strip())
        title = cols[1].get_text(strip=True)
        typ = cols[2].text.strip()
        year = int(cols[3].text.strip()) if cols[3].text.strip().isdigit() else None
        status = cols[4].text.strip()

        results.append({
            "id": anime_id,
            "title": title,
            "type": typ,
            "year": year,
            "status": status,
        })
    return results
