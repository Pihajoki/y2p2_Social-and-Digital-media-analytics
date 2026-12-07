# Lisätään tarvittavat kirjastot
from newsapi import NewsApiClient
import requests
from env import api_key
from textblob import TextBlob
import matplotlib.pyplot as plt

# Määritellään meidän URL millä haetaan tietoa.
url = f"https://newsapi.org/v2/everything?q='datacenter'&language=en&apiKey={api_key}"

# Tehdään GET pyyntö News API:in.
response = requests.get(url)
# Muunnetaan API avaimella saatu vastaus JSON formaatista Python muotoon.
data = response.json()
# Suodatetaan uutisten otsikko artikkelien listasta.
titles = [article['title'] for article in data['articles']]

# Säädetään hakutulosten määrää, montako haluamme listata.
limited_titles = titles[:10]

# Määritellään funktio joka anaalysoi sentimentin annetusta tekstistä.
def analyze_sentiment(text):
    analysis = TextBlob(text)
    return analysis.sentiment.polarity

# Analysoidaan sentimentti jokaiselle artikkelille.
sentiments = [analyze_sentiment(title) for title in limited_titles]

# Visuaalisoidaan tulos
plt.figure(figsize=(10, 5))
plt.barh(limited_titles, sentiments, color='skyblue')
plt.xlabel('Sentiment Polarity')
plt.title('Sentiment Analysis of News Titles')
plt.show()