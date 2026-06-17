import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel
from src.utils import log_info, log_error

class ContentRecommender:
    """
    A Content-Based Recommendation System using TF-IDF of title descriptions,
    genres, cast, and directors to compute similarities.
    """
    def __init__(self, df):
        log_info("Initializing Content-Based Recommender Model...")
        self.df = df.reset_index(drop=True)
        
        # Create metadata soup (features text block)
        self.df['metadata_soup'] = (
            self.df['description'].fillna('') + ' ' +
            self.df['listed_in'].fillna('').str.replace(',', ' ') + ' ' +
            self.df['cast'].fillna('').str.replace(',', ' ') + ' ' +
            self.df['director'].fillna('').str.replace(',', ' ')
        )
        
        # Vectorize text soup using TF-IDF
        log_info("Vectorizing metadata soup using TF-IDF Vectorizer...")
        self.tfidf = TfidfVectorizer(stop_words='english', max_features=5000)
        self.tfidf_matrix = self.tfidf.fit_transform(self.df['metadata_soup'])
        
        # Compute Cosine Similarity Matrix (linear kernel is equivalent because TF-IDF is L2-normalized)
        log_info("Computing pairwise cosine similarity scores...")
        self.cosine_sim = linear_kernel(self.tfidf_matrix, self.tfidf_matrix)
        
        # Create a mapping of lowercased titles to DataFrame indices
        self.indices = pd.Series(self.df.index, index=self.df['title'].str.lower().str.strip()).drop_duplicates()
        log_info("Recommender model trained and ready.")

    def get_recommendations(self, title, top_n=10):
        """
        Recommends the top N most similar titles based on a query title.
        Supports case-insensitive search and fallback substring matching.
        """
        title_clean = str(title).lower().strip()
        
        if title_clean not in self.indices.index:
            # Fallback: substring matching
            matches = self.df[self.df['title'].str.lower().str.contains(title_clean, na=False)]
            if matches.empty:
                log_error(f"Title '{title}' not found in Netflix catalog.")
                return pd.DataFrame(columns=['title', 'type', 'listed_in', 'description', 'similarity_score'])
            idx = matches.index[0]
            matched_title = matches.iloc[0]['title']
            log_info(f"Query '{title}' not found. Found close match: '{matched_title}' (Index: {idx})")
        else:
            idx = self.indices[title_clean]
            if isinstance(idx, pd.Series):
                idx = idx.iloc[0] # Handle duplicate titles if any
            matched_title = self.df.loc[idx, 'title']
            log_info(f"Generating recommendations for title: '{matched_title}' (Index: {idx})")

        # Get pairwise similarity scores of all titles with the target title
        sim_scores = list(enumerate(self.cosine_sim[idx]))
        
        # Sort by similarity score descending
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        
        # Get top N matches, excluding the query title itself (which is index 0)
        sim_scores = sim_scores[1:top_n+1]
        
        # Retrieve indices and scores
        indices = [i[0] for i in sim_scores]
        scores = [i[1] for i in sim_scores]
        
        # Create results DataFrame
        results = self.df.iloc[indices].copy()
        results['similarity_score'] = scores
        
        return results[['title', 'type', 'listed_in', 'description', 'similarity_score']].reset_index(drop=True)
