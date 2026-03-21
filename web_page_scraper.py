import requests
from bs4 import BeautifulSoup
import string
import os

BASE_URL = "https://www.nature.com"
URL = "https://www.nature.com/nature/articles?sort=PubDate&year=2022&page="


def clean_filename(title):
    # видаляємо розділові знаки
    translator = str.maketrans('', '', string.punctuation)
    title = title.translate(translator)

    # замінюємо пробіли на _
    title = title.replace(" ", "_")

    return title


def get_article_text(article_url):
    response = requests.get(article_url)
    soup = BeautifulSoup(response.text, "html.parser")

    # шукаємо текст статті
    article_body = soup.find("div", class_=lambda x: x and "body" in x)

    if article_body:
        return article_body.get_text().strip()

    return None


def parse_page(page_number, article_type):
    page_url = URL + str(page_number)
    response = requests.get(page_url)
    soup = BeautifulSoup(response.text, "html.parser")

    articles = soup.find_all("article")

    folder_name = f"Page_{page_number}"
    os.makedirs(folder_name, exist_ok=True)

    for article in articles:

        type_tag = article.find("span", {"data-test": "article.type"})

        if type_tag and type_tag.text.strip() == article_type:

            link_tag = article.find("a", {"data-track-action": "view article"})
            title = link_tag.text.strip()
            link = link_tag.get("href")

            article_url = BASE_URL + link

            text = get_article_text(article_url)

            if text:
                filename = clean_filename(title) + ".txt"
                filepath = os.path.join(folder_name, filename)

                with open(filepath, "wb") as file:
                    file.write(text.encode("utf-8"))


# ----------- MAIN -----------

pages = int(input())
article_type = input()

for i in range(1, pages + 1):
    parse_page(i, article_type)

print("Saved all articles.")