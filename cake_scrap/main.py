from bs4 import BeautifulSoup
import requests

opened_file = open("recette.html", "r")
html_content = opened_file.read()
opened_file.close()

soup = BeautifulSoup(html_content, 'html.parser')

titre_h1 = soup.find("h1")
paragraphe = soup.find("p", class_="description")

#image_content = soup.find("img")
#table_info = soup.find("table", class_="info")
print(titre_h1.text)
print(paragraphe)
#print(image_content['src'])
#print(table_info.prettify())