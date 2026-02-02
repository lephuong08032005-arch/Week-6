import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from wordcloud import WordCloud, STOPWORDS, ImageColorGenerator

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from wordcloud import WordCloud, STOPWORDS, ImageColorGenerator

#Load dataset from CSV file
df = pd.read_csv('omicron.csv')
print(df.head())
print(df.info())

#Import additional libraries for text preprocessing
import nltk
import re
nltk.download('stopwords')
stemmer=nltk.SnowballStemmer("english")
from nltk.corpus import stopwords
import string
stop_words=set(stopwords.words('english'))


#define a function to clean text data
def clean_text (text):
    text = str(text).lower()
    text = re.sub ('\[.*?\]', '', text) 
    text = re.sub ('https?://\S+|www\.\S+', '', text)
    text = re.sub ('<.*?>+', '', text)
    text = re.sub ('[%s]' % re.escape (string.punctuation), '', text)
    text = re.sub ('\n', '', text)
    text = re.sub ('\w*\d\w*', '', text)
    text = [word for word in text.split(' ') if word not in stop_words]
    text = " ".join(text)
    return text
df ['cleaned_text'] = df['text'].apply(clean_text)
print(df['cleaned_text'].head())
print (df.info())

#Apply cleaning function to the "text" column in dataset
text = df['cleaned_text']
 
#generate word cloud from cleaned text data
all_words = ' '.join([text for text in df['cleaned_text']])
wordcloud = WordCloud(width=800, height=500, random_state=21, max_font_size=110).generate(all_words)
plt.figure(figsize=(10, 7))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis('off')
plt.show()

#perform sentiment analysis using VADER
nltk.download('vader_lexicon')
sentiment = SentimentIntensityAnalyzer()
df['sentiment_score'] = df['cleaned_text'].apply(lambda x: sentiment.polarity_scores(x)['compound'])

#Extract sentiment scores for text entries
data ("positive") = (sentiment.polarity_scores(i)['pos'] for i in df['cleaned_text'])
data ("negative") = (sentiment.polarity_scores(i)['neg'] for i in df['cleaned_text'])
data ("neutral") = (sentiment.polarity_scores(i)['neu'] for i in df['cleaned_text'])

#keep only relevant columns 
data = data [['text', 'positive', 'negative', 'neutral']]
print (data.head())
results 

#Sum up sentiment scores across all text entries
total_sentiment_score = df['sentiment_score'].sum()
print(f'Total Sentiment Score: {total_sentiment_score}')

#Call function with aggregated sentiment scores
sentiment_scores
print (f"Sentiment Scores: {sentiment_scores}") 


