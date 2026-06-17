import pandas as pd
import numpy as np
from src.data_cleaning import split_and_explode
from src.utils import log_info

def get_movies_vs_tvshows(df):
    """Returns the count of content by type (Movies vs TV Shows)."""
    return df['type'].value_counts()

def get_ratings_distribution(df):
    """Returns the ratings distribution count."""
    return df['rating'].value_counts()

def get_content_growth_by_release_year(df):
    """Returns a DataFrame with release year as index, and Movie and TV Show counts as columns."""
    growth = df.groupby(['release_year', 'type']).size().unstack(fill_value=0)
    return growth

def get_content_added_by_year(df):
    """Returns a DataFrame with year_added as index, and Movie and TV Show counts as columns."""
    # Filter out null dates or 'Unknown' strings if needed, or group all
    # Let's drop rows where year_added is null for clean year analysis
    df_valid = df.dropna(subset=['year_added'])
    added_year = df_valid.groupby(['year_added', 'type']).size().unstack(fill_value=0)
    return added_year

def get_content_added_by_month(df):
    """Returns a DataFrame with month name as index (ordered calendar-wise), and Movie and TV Show counts as columns."""
    df_valid = df.dropna(subset=['month_number_added'])
    # Group by month number and name
    month_data = df_valid.groupby(['month_number_added', 'month_added', 'type']).size().unstack(fill_value=0)
    # Reset index to make it easy to sort and return
    month_data = month_data.reset_index(level=0, drop=True)
    return month_data

def get_top_genres(df, top_n=20):
    """Splits multiple genres and returns the top N genres with counts."""
    exploded_df = split_and_explode(df, 'listed_in')
    return exploded_df['listed_in'].value_counts().head(top_n)

def get_top_countries(df, top_n=20):
    """Splits multiple countries and returns the top N countries with counts."""
    exploded_df = split_and_explode(df, 'country')
    # Exclude 'Unknown' if we want clean countries, or keep it. Let's keep it but note it.
    return exploded_df['country'].value_counts().head(top_n)

def get_top_directors(df, top_n=20):
    """Splits multiple directors and returns the top N directors, excluding 'Unknown'."""
    exploded_df = split_and_explode(df, 'director')
    directors_counts = exploded_df[exploded_df['director'] != 'Unknown']['director'].value_counts()
    return directors_counts.head(top_n)

def get_top_actors(df, top_n=20):
    """Splits multiple actors and returns the top N actors, excluding 'Unknown'."""
    exploded_df = split_and_explode(df, 'cast')
    actors_counts = exploded_df[exploded_df['cast'] != 'Unknown']['cast'].value_counts()
    return actors_counts.head(top_n)

def get_movie_duration_stats(df):
    """Returns descriptive statistics for Movie durations."""
    movies = df[df['type'] == 'Movie']
    return movies['duration_minutes'].describe()

def get_tv_show_seasons_distribution(df):
    """Returns frequency of TV Show seasons."""
    tv_shows = df[df['type'] == 'TV Show']
    return tv_shows['duration_seasons'].value_counts().sort_index()

def get_top_release_years(df, top_n=20):
    """Returns the top N release years by content counts."""
    return df['release_year'].value_counts().head(top_n)

def get_oldest_content(df, top_n=10):
    """Returns the top N oldest content based on release year."""
    return df.sort_values(by='release_year', ascending=True)[['title', 'type', 'release_year', 'country', 'rating']].head(top_n)

def get_newest_content(df, top_n=10):
    """Returns the top N newest content based on release year and date added."""
    # We sort by release_year descending, then by date_added_dt descending
    return df.sort_values(by=['release_year', 'date_added_dt'], ascending=[False, False])[['title', 'type', 'release_year', 'date_added', 'country']].head(top_n)

def get_country_vs_type(df, top_countries_list=None, top_n=10):
    """
    Returns a pivot table comparing type (Movie vs TV Show) for top countries.
    """
    exploded = split_and_explode(df, 'country')
    if top_countries_list is None:
        # Get top N countries (excluding 'Unknown' or including, let's include)
        top_countries_list = exploded['country'].value_counts().head(top_n).index.tolist()
    
    filtered = exploded[exploded['country'].isin(top_countries_list)]
    country_type = filtered.groupby(['country', 'type']).size().unstack(fill_value=0)
    # Sort by total content count descending
    country_type['Total'] = country_type.sum(axis=1)
    country_type = country_type.sort_values(by='Total', ascending=False).drop(columns=['Total'])
    return country_type

def get_rating_vs_type(df):
    """Returns a pivot table of rating vs type."""
    return df.groupby(['rating', 'type']).size().unstack(fill_value=0)

def get_genre_vs_type(df, top_genres_list=None, top_n=10):
    """Returns a pivot table comparing type (Movie vs TV Show) for top genres."""
    exploded = split_and_explode(df, 'listed_in')
    if top_genres_list is None:
        top_genres_list = exploded['listed_in'].value_counts().head(top_n).index.tolist()
        
    filtered = exploded[exploded['listed_in'].isin(top_genres_list)]
    genre_type = filtered.groupby(['listed_in', 'type']).size().unstack(fill_value=0)
    genre_type['Total'] = genre_type.sum(axis=1)
    genre_type = genre_type.sort_values(by='Total', ascending=False).drop(columns=['Total'])
    return genre_type

def get_avg_movie_duration_by_year(df, min_year=2000):
    """Returns average movie duration by release year for release years >= min_year."""
    movies = df[(df['type'] == 'Movie') & (df['release_year'] >= min_year)]
    return movies.groupby('release_year')['duration_minutes'].mean()

def get_top_countries_by_type(df, content_type='Movie', top_n=10):
    """Returns top countries filtering by type (Movie or TV Show)."""
    filtered = df[df['type'] == content_type]
    exploded = split_and_explode(filtered, 'country')
    return exploded['country'].value_counts().head(top_n)

def get_correlation_matrix(df):
    """Computes correlation matrix for numeric features."""
    numeric_cols = ['release_year', 'duration_minutes', 'duration_seasons', 'year_added']
    # Filter rows with non-null values for these columns
    df_numeric = df[numeric_cols].apply(pd.to_numeric, errors='coerce')
    return df_numeric.corr()

def detect_outliers(df):
    """
    Identifies outliers in Movie duration and TV Show seasons.
    Uses IQR method.
    """
    outliers = {}
    
    # Movie Duration Outliers
    movies = df[df['type'] == 'Movie'].dropna(subset=['duration_minutes'])
    if not movies.empty:
        q1 = movies['duration_minutes'].quantile(0.25)
        q3 = movies['duration_minutes'].quantile(0.75)
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr
        
        movie_outliers = movies[(movies['duration_minutes'] < lower_bound) | (movies['duration_minutes'] > upper_bound)]
        outliers['movies_short'] = movie_outliers[movie_outliers['duration_minutes'] < lower_bound].sort_values(by='duration_minutes')[['title', 'duration_minutes', 'release_year']]
        outliers['movies_long'] = movie_outliers[movie_outliers['duration_minutes'] > upper_bound].sort_values(by='duration_minutes', ascending=False)[['title', 'duration_minutes', 'release_year']]
        outliers['movie_bounds'] = (lower_bound, upper_bound)
        
    # TV Show Season Outliers
    tv_shows = df[df['type'] == 'TV Show'].dropna(subset=['duration_seasons'])
    if not tv_shows.empty:
        q1 = tv_shows['duration_seasons'].quantile(0.25)
        q3 = tv_shows['duration_seasons'].quantile(0.75)
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr
        
        tv_outliers = tv_shows[(tv_shows['duration_seasons'] < lower_bound) | (tv_shows['duration_seasons'] > upper_bound)]
        outliers['tv_outliers'] = tv_outliers.sort_values(by='duration_seasons', ascending=False)[['title', 'duration_seasons', 'release_year']]
        outliers['tv_bounds'] = (lower_bound, upper_bound)
        
    return outliers
