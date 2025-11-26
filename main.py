import pandas as pd
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from newspaper import Article
import random

# Download necessary NLTK data (only needs to be done once)
try:
    nltk.data.find('sentiment/vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

# Sample User Profiles (Interest-based)
users = {
    'user1': {'interests': ['technology', 'artificial intelligence', 'space exploration']},
    'user2': {'interests': ['politics', 'economics', 'international relations']},
    'user3': {'interests': ['sports', 'football', 'basketball']},
    'user4': {'interests': ['environment', 'climate change', 'renewable energy']}
}

# Sample News Articles (Simulated)
articles = [
    {'title': 'New AI Model Revolutionizes Healthcare', 'content': 'A new artificial intelligence model promises to revolutionize healthcare with improved diagnostics and personalized treatment plans.', 'category': 'technology', 'source_bias': 0.1}, # Slightly left-leaning
    {'title': 'Economic Growth Slows Down Globally', 'content': 'Global economic growth is slowing down due to various factors including inflation and geopolitical tensions.', 'category': 'economics', 'source_bias': -0.2}, # Slightly right-leaning
    {'title': 'SpaceX Launches New Satellite Mission', 'content': 'SpaceX successfully launched a new satellite mission to expand global internet coverage.', 'category': 'space exploration', 'source_bias': 0.0}, # Neutral
    {'title': 'Climate Change Impacts Worsen', 'content': 'The impacts of climate change are worsening, with rising sea levels and extreme weather events becoming more frequent.', 'category': 'climate change', 'source_bias': 0.3}, # Leaning left
    {'title': 'Football Team Wins Championship', 'content': 'The local football team won the championship after a thrilling final game.', 'category': 'sports', 'source_bias': 0.0}, # Neutral
    {'title': 'Political Debate Heats Up', 'content': 'A heated political debate took place regarding new economic policies.', 'category': 'politics', 'source_bias': -0.1}, # Slightly right-leaning
    {'title': 'Renewable Energy Investments Surge', 'content': 'Investments in renewable energy are surging as countries aim to reduce carbon emissions.', 'category': 'renewable energy', 'source_bias': 0.2}, # Leaning left
    {'title': 'Basketball Star Announces Retirement', 'content': 'A famous basketball star announced their retirement after a successful career.', 'category': 'sports', 'source_bias': 0.0}, # Neutral
    {'title': 'International Relations at a Crossroads', 'content': 'International relations are at a crossroads due to increasing global tensions.', 'category': 'international relations', 'source_bias': -0.1}, # Slightly right-leaning
    {'title': 'New Tech Gadget Released', 'content': 'A new tech gadget was released to the public, offering innovative features.', 'category': 'technology', 'source_bias': 0.0}  # Neutral
]

# Function to calculate content relevance based on user interests
def calculate_relevance(user_interests, article_content):
    common_interests = set(user_interests).intersection(article_content.lower().split())
    return len(common_interests)

# Function to detect bias using sentiment analysis (simplified)
def detect_bias(article_content):
    analyzer = SentimentIntensityAnalyzer()
    scores = analyzer.polarity_scores(article_content)
    return scores['compound']  # Compound score indicates overall sentiment

# Function to recommend articles to a user
def recommend_articles(user_id, articles, num_recommendations=3):
    user = users[user_id]
    user_interests = user['interests']
    
    # Calculate relevance scores for each article
    relevance_scores = []
    for article in articles:
        relevance = calculate_relevance(user_interests, article['content'])
        relevance_scores.append(relevance)
    
    # Combine relevance scores with bias scores
    combined_scores = []
    for i, article in enumerate(articles):
        bias_score = detect_bias(article['content'])
        # Adjust relevance score based on bias (mitigation)
        adjusted_score = relevance_scores[i] - (article['source_bias'] * 0.5) # Simple bias penalty
        combined_scores.append(adjusted_score)
    
    # Sort articles by combined score
    article_scores = list(zip(articles, combined_scores))
    recommended_articles = sorted(article_scores, key=lambda x: x[1], reverse=True)[:num_recommendations]
    
    return recommended_articles

# Example usage: Recommend articles for user1
user_id = 'user1'
recommendations = recommend_articles(user_id, articles)

print(f"Recommended articles for {user_id}:")
for article, score in recommendations:
    print(f"- {article['title']} (Relevance Score: {score})")

# Example of fetching and processing a real article (commented out to avoid external dependencies during testing)
# try:
#     article_url = 'https://www.bbc.com/news/world-us-canada-67298478' # Replace with actual URL
#     article = Article(article_url)
#     article.download()
#     article.parse()
#     article_text = article.text
#     bias = detect_bias(article_text)
#     print(f"Bias score for article from {article_url}: {bias}")
# except Exception as e:
#     print(f"Error fetching or processing article: {e}")