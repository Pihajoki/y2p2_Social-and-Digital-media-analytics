# Lisätään tarvittavat kirjastot
from newsapi import NewsApiClient
import requests
from env import api_key

# Määritellään meidän URL millä haetaan tietoa.
url = f"https://newsapi.org/v2/everything?q='datacenter'&language=en&apiKey={api_key}"

# Tehdään GET pyyntö News API:in.
response = requests.get(url)

# Muunnetaan API avaimella saatu vastaus JSON formaatista Python muotoon.
data = response.json()

# Suodatetaan uutisten otsikko artikkelien listasta.
titles = [article['title'] for article in data['articles']]

# Säädetään hakutulosten määrää, montako haluamme listata.
limited_titles = titles[:5]

# Tulostetaan numeroitu lista otsikoista
for i, title in enumerate(limited_titles, start=1):
    print(f"{i}. {title}")