import pandas as pd
from textblob import TextBlob

# Load Dataset
data = pd.read_csv("reviews.csv")

# Sentiment Analysis
def analyze_sentiment(review):
    polarity = TextBlob(review).sentiment.polarity

    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

# Apply Sentiment Analysis
data["Sentiment"] = data["Review"].apply(analyze_sentiment)

# Display Results
print("Sentiment Analysis Results:")
print(data)

# Count Sentiments
print("\nSentiment Summary:")
print(data["Sentiment"].value_counts())

# Save Results
data.to_csv("sentiment_results.csv", index=False)

print("\nResults saved successfully!")