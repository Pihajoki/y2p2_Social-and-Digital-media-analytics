# Lisätään tarvittavat kirjastot
import requests
from env import api_key
from textblob import TextBlob

# Määritellään meidän URL millä haetaan tietoa.
url = f"https://newsapi.org/v2/everything?q='datacenter'&language=en&apiKey={api_key}"

# Tehdään GET pyyntö News API:in.
response = requests.get(url)

# tarkistetaan että HTTP pyyntö menee läpi (sama 200 koodi, kuin postmanissa)
if response.status_code == 200:

# Muunnetaan API avaimella saatu vastaus JSON formaatista Python muotoon.
    data = response.json()

# Suodatetaan uutisten otsikko artikkelien listasta.
    titles = [article['title'] for article in data.get('articles', [])]
else:
    print(f"Error: {response.status_code}, Response: {response.text}")
    titles = []

# Säädetään hakutulosten määrää, montako haluamme listata.
limited_titles = titles[:42]

# Määritellään funktio joka anaalysoi sentimentin annetusta tekstistä.
def analyze_sentiment(text):
    analysis = TextBlob(text)
    return analysis.sentiment.polarity

# Kategoriat
positive_titles = []
negative_titles = []
neutral_titles = []

# Syötetään data kategorioihin, polarity pisteytyksen perusteella.
for title in limited_titles:
    polarity = analyze_sentiment(title)
    if polarity > 0:
        positive_titles.append((title, polarity))
    elif polarity < 0:
        negative_titles.append((title, polarity))
    else:
        neutral_titles.append((title, polarity))

# Tulostetaan tulokset
print("\n--- Positive Titles ---")
for t, p in positive_titles:
    print(f"{t} | Polarity: {p}")

print("\n--- Negative Titles ---")
for t, p in negative_titles:
    print(f"{t} | Polarity: {p}")

print("\n--- Neutral Titles ---")
for t, p in neutral_titles:
    print(f"{t} | Polarity: {p}")

# Yhteenveto
print("\nSummary:")
print(f"Positive: {len(positive_titles)}")
print(f"Negative: {len(negative_titles)}")
print(f"Neutral: {len(neutral_titles)}")