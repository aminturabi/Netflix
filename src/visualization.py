import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from src.utils import get_image_path, log_info

# Global style variables (Netflix-themed palette)
NETFLIX_RED = '#E50914'
CHARCOAL = '#221F1F'
LIGHT_GRAY = '#F5F5F1'
SLATE_GRAY = '#564D4D'
GOLD = '#FFC107'
MUTED_BLUE = '#007A87'
TEAL = '#4682B4'

# Set default font sizes and style elements for premium look
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['xtick.labelsize'] = 10
plt.rcParams['ytick.labelsize'] = 10
plt.rcParams['grid.alpha'] = 0.3
plt.rcParams['grid.color'] = '#D3D3D3'

def save_and_close(filename):
    """Utility to save the current plot and close it to free memory."""
    path = get_image_path(filename)
    plt.savefig(path, bbox_inches='tight', dpi=150)
    plt.close()
    log_info(f"Saved visualization: {filename}")

def plot_movie_vs_tvshow_pie(type_counts):
    """11. Movie vs TV Show Pie Chart"""
    fig, ax = plt.subplots(figsize=(6, 6))
    colors = [NETFLIX_RED, SLATE_GRAY]
    
    wedges, texts, autotexts = ax.pie(
        type_counts, 
        labels=type_counts.index, 
        autopct='%1.1f%%', 
        startangle=90, 
        colors=colors,
        explode=(0.05, 0),
        shadow=True,
        textprops=dict(color='black')
    )
    plt.setp(autotexts, size=11, weight="bold", color="white")
    ax.set_title("Netflix Content Distribution: Movies vs TV Shows", pad=20, weight="bold")
    save_and_close("movie_vs_tvshow_pie.png")

def plot_ratings_distribution(rating_counts):
    """1. Ratings Distribution"""
    fig, ax = plt.subplots(figsize=(12, 6))
    colors = [NETFLIX_RED if i < 3 else SLATE_GRAY for i in range(len(rating_counts))]
    
    rating_counts.plot(kind='bar', color=colors, edgecolor=CHARCOAL, ax=ax)
    ax.set_title("Netflix Content Ratings Distribution", weight="bold", pad=15)
    ax.set_xlabel("Rating Code")
    ax.set_ylabel("Count")
    ax.grid(axis='y', linestyle='--')
    plt.xticks(rotation=45)
    plt.tight_layout()
    save_and_close("ratings_distribution.png")

def plot_content_growth(growth_df):
    """2. Content Growth by Release Year"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    growth_df.plot(kind='line', ax=ax, color=[NETFLIX_RED, SLATE_GRAY], linewidth=2.5)
    ax.set_title("Netflix Content Library Growth: Cumulative Release Years", weight="bold", pad=15)
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Number of Titles")
    ax.grid(True, linestyle='--')
    ax.set_xlim(1980, 2021) # Zoom in on the main growth period
    ax.legend(["Movies", "TV Shows"])
    plt.tight_layout()
    save_and_close("content_growth_by_release_year.png")

def plot_content_added_by_year(added_year_df):
    """3. Netflix Content Added by Year"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Exclude recent partial years if they distort trends (dataset ends late 2021)
    added_year_df = added_year_df[added_year_df.index >= 2008]
    added_year_df.plot(kind='bar', stacked=True, ax=ax, color=[NETFLIX_RED, SLATE_GRAY], edgecolor=CHARCOAL)
    
    ax.set_title("Volume of Netflix Content Added Annually", weight="bold", pad=15)
    ax.set_xlabel("Year Added")
    ax.set_ylabel("Number of Titles Added")
    ax.grid(axis='y', linestyle='--')
    plt.xticks(rotation=0)
    ax.legend(["Movies", "TV Shows"])
    plt.tight_layout()
    save_and_close("content_added_by_year.png")

def plot_content_added_by_month(added_month_df):
    """4. Netflix Content Added by Month"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    added_month_df.plot(kind='bar', ax=ax, color=[NETFLIX_RED, SLATE_GRAY], edgecolor=CHARCOAL, width=0.8)
    ax.set_title("Netflix Content Releases by Month", weight="bold", pad=15)
    ax.set_xlabel("Month")
    ax.set_ylabel("Number of Releases")
    ax.grid(axis='y', linestyle='--')
    plt.xticks(rotation=45)
    ax.legend(["Movies", "TV Shows"])
    plt.tight_layout()
    save_and_close("content_added_by_month.png")

def plot_top_genres(genre_counts):
    """5. Top Genres"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    genre_counts.sort_values(ascending=True).plot(kind='barh', color=NETFLIX_RED, edgecolor=CHARCOAL, ax=ax)
    ax.set_title("Top 20 Content Genres on Netflix", weight="bold", pad=15)
    ax.set_xlabel("Frequency (Includes Multi-genre Titles)")
    ax.set_ylabel("Genre")
    ax.grid(axis='x', linestyle='--')
    plt.tight_layout()
    save_and_close("top_genres.png")

def plot_top_countries(country_counts):
    """6. Top Countries (split multiple countries correctly)"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Exclude Unknown for clean visualization or highlight it
    country_counts_clean = country_counts[country_counts.index != 'Unknown'].head(15)
    country_counts_clean.sort_values(ascending=True).plot(kind='barh', color=MUTED_BLUE, edgecolor=CHARCOAL, ax=ax)
    ax.set_title("Top 15 Producing Countries of Netflix Content", weight="bold", pad=15)
    ax.set_xlabel("Production Volume (Exploded for Shared Productions)")
    ax.set_ylabel("Country")
    ax.grid(axis='x', linestyle='--')
    plt.tight_layout()
    save_and_close("top_countries.png")

def plot_top_directors(director_counts):
    """7. Top Directors"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    director_counts.sort_values(ascending=True).plot(kind='barh', color=SLATE_GRAY, edgecolor=CHARCOAL, ax=ax)
    ax.set_title("Top 20 Directors of Netflix Content", weight="bold", pad=15)
    ax.set_xlabel("Number of Projects Directed")
    ax.set_ylabel("Director Name")
    ax.grid(axis='x', linestyle='--')
    plt.tight_layout()
    save_and_close("top_directors.png")

def plot_top_actors(actor_counts):
    """8. Top Actors"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    actor_counts.sort_values(ascending=True).plot(kind='barh', color=GOLD, edgecolor=CHARCOAL, ax=ax)
    ax.set_title("Top 20 Star Cast (Actors) on Netflix", weight="bold", pad=15)
    ax.set_xlabel("Number of Starring Roles")
    ax.set_ylabel("Actor Name")
    ax.grid(axis='x', linestyle='--')
    plt.tight_layout()
    save_and_close("top_actors.png")

def plot_movie_duration_distribution(movie_durations):
    """9. Movie Duration Distribution (Histogram)"""
    fig, ax = plt.subplots(figsize=(10, 6))
    
    movie_durations = movie_durations.dropna()
    ax.hist(movie_durations, bins=30, color=NETFLIX_RED, edgecolor=CHARCOAL, alpha=0.85)
    ax.axvline(movie_durations.mean(), color='blue', linestyle='--', linewidth=1.5, label=f"Mean: {movie_durations.mean():.1f} min")
    ax.axvline(movie_durations.median(), color='green', linestyle='-', linewidth=1.5, label=f"Median: {movie_durations.median():.1f} min")
    
    ax.set_title("Distribution of Movie Durations (Running Times)", weight="bold", pad=15)
    ax.set_xlabel("Runtime (Minutes)")
    ax.set_ylabel("Count of Movies")
    ax.grid(True, linestyle='--')
    ax.legend()
    plt.tight_layout()
    save_and_close("movie_duration_distribution.png")

def plot_tv_show_seasons_distribution(season_counts):
    """10. TV Show Seasons Distribution"""
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # We display up to 10 seasons or all, let's display up to 10 and bucket >10
    display_seasons = season_counts.copy()
    season_counts.plot(kind='bar', color=MUTED_BLUE, edgecolor=CHARCOAL, ax=ax)
    ax.set_title("Distribution of TV Show Runtimes (Seasons)", weight="bold", pad=15)
    ax.set_xlabel("Number of Seasons")
    ax.set_ylabel("Number of TV Shows")
    ax.grid(axis='y', linestyle='--')
    plt.xticks(rotation=0)
    plt.tight_layout()
    save_and_close("tv_show_seasons_distribution.png")

def plot_top_release_years(year_counts):
    """12. Top 20 Release Years"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    year_counts.plot(kind='bar', color=SLATE_GRAY, edgecolor=CHARCOAL, ax=ax)
    ax.set_title("Top 20 Content Release Years on Netflix", weight="bold", pad=15)
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Title Counts")
    ax.grid(axis='y', linestyle='--')
    plt.xticks(rotation=45)
    plt.tight_layout()
    save_and_close("top_20_release_years.png")

def plot_country_vs_type(country_type_df):
    """15. Country vs Type comparison"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    country_type_df.plot(kind='bar', ax=ax, color=[NETFLIX_RED, SLATE_GRAY], edgecolor=CHARCOAL, width=0.8)
    ax.set_title("Netflix Content Portfolio by Country: Movies vs TV Shows", weight="bold", pad=15)
    ax.set_xlabel("Country")
    ax.set_ylabel("Number of Titles")
    ax.grid(axis='y', linestyle='--')
    plt.xticks(rotation=45)
    ax.legend(["Movies", "TV Shows"])
    plt.tight_layout()
    save_and_close("country_vs_type.png")

def plot_rating_vs_type(rating_type_df):
    """16. Rating vs Type comparison"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    rating_type_df.plot(kind='bar', ax=ax, color=[NETFLIX_RED, SLATE_GRAY], edgecolor=CHARCOAL, width=0.8)
    ax.set_title("Netflix Content Ratings by Media Type", weight="bold", pad=15)
    ax.set_xlabel("Rating Class")
    ax.set_ylabel("Count")
    ax.grid(axis='y', linestyle='--')
    plt.xticks(rotation=45)
    ax.legend(["Movies", "TV Shows"])
    plt.tight_layout()
    save_and_close("rating_vs_type.png")

def plot_genre_vs_type(genre_type_df):
    """17. Genre vs Type comparison"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    genre_type_df.plot(kind='bar', ax=ax, color=[NETFLIX_RED, SLATE_GRAY], edgecolor=CHARCOAL, width=0.8)
    ax.set_title("Netflix Content Distribution by Top Genres and Type", weight="bold", pad=15)
    ax.set_xlabel("Genre")
    ax.set_ylabel("Number of Titles")
    ax.grid(axis='y', linestyle='--')
    plt.xticks(rotation=45)
    ax.legend(["Movies", "TV Shows"])
    plt.tight_layout()
    save_and_close("genre_vs_type.png")

def plot_avg_movie_duration(avg_duration_series):
    """18. Average Movie Duration"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    avg_duration_series.plot(kind='line', ax=ax, color=NETFLIX_RED, marker='o', linewidth=2.5)
    ax.set_title("Trend of Average Movie Runtimes Over Release Years", weight="bold", pad=15)
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Average Runtime (Minutes)")
    ax.grid(True, linestyle='--')
    plt.tight_layout()
    save_and_close("average_movie_duration.png")

def plot_top_countries_movies(movies_country_counts):
    """19. Top Countries by Movies"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    movies_country_counts = movies_country_counts[movies_country_counts.index != 'Unknown']
    movies_country_counts.plot(kind='bar', color=NETFLIX_RED, edgecolor=CHARCOAL, ax=ax)
    ax.set_title("Top Countries Producing Movies on Netflix", weight="bold", pad=15)
    ax.set_xlabel("Country")
    ax.set_ylabel("Movie Counts")
    ax.grid(axis='y', linestyle='--')
    plt.xticks(rotation=45)
    plt.tight_layout()
    save_and_close("top_countries_by_movies.png")

def plot_top_countries_tv_shows(tv_country_counts):
    """20. Top Countries by TV Shows"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    tv_country_counts = tv_country_counts[tv_country_counts.index != 'Unknown']
    tv_country_counts.plot(kind='bar', color=SLATE_GRAY, edgecolor=CHARCOAL, ax=ax)
    ax.set_title("Top Countries Producing TV Shows on Netflix", weight="bold", pad=15)
    ax.set_xlabel("Country")
    ax.set_ylabel("TV Show Counts")
    ax.grid(axis='y', linestyle='--')
    plt.xticks(rotation=45)
    plt.tight_layout()
    save_and_close("top_countries_by_tv_shows.png")

def plot_correlation_matrix(corr_df):
    """Advanced Analysis: Correlation Matrix Heatmap using matplotlib"""
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Generate custom heat map using matshow
    cax = ax.matshow(corr_df, cmap='coolwarm', vmin=-1, vmax=1)
    fig.colorbar(cax)
    
    # Set tick labels
    ax.set_xticks(np.arange(len(corr_df.columns)))
    ax.set_yticks(np.arange(len(corr_df.index)))
    ax.set_xticklabels(corr_df.columns, rotation=45, ha='left')
    ax.set_yticklabels(corr_df.index)
    
    # Add correlation values inside cells as labels
    for (i, j), val in np.ndenumerate(corr_df.values):
        ax.text(j, i, f"{val:.2f}", ha='center', va='center', 
                color='black' if abs(val) < 0.7 else 'white', weight='bold')
                
    ax.set_title("Correlation Heatmap of Numeric Features", weight="bold", y=1.2)
    plt.tight_layout()
    save_and_close("correlation_matrix.png")

def plot_outliers_boxplots(df):
    """Advanced Analysis: Outliers detection Boxplots"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))
    
    # Movie boxplot
    movies_data = df[df['type'] == 'Movie']['duration_minutes'].dropna()
    ax1.boxplot(movies_data, patch_artist=True, 
                boxprops=dict(facecolor=NETFLIX_RED, color=CHARCOAL),
                medianprops=dict(color='white', linewidth=2),
                flierprops=dict(marker='o', markerfacecolor='black', markersize=5))
    ax1.set_title("Movie Running Times Boxplot", weight="bold")
    ax1.set_ylabel("Duration (Minutes)")
    ax1.set_xticklabels(["Movies"])
    ax1.grid(axis='y', linestyle='--')
    
    # TV Show boxplot
    tv_data = df[df['type'] == 'TV Show']['duration_seasons'].dropna()
    ax2.boxplot(tv_data, patch_artist=True,
                boxprops=dict(facecolor=MUTED_BLUE, color=CHARCOAL),
                medianprops=dict(color='white', linewidth=2),
                flierprops=dict(marker='o', markerfacecolor='black', markersize=5))
    ax2.set_title("TV Show Seasons Boxplot", weight="bold")
    ax2.set_ylabel("Number of Seasons")
    ax2.set_xticklabels(["TV Shows"])
    ax2.grid(axis='y', linestyle='--')
    
    plt.suptitle("Outlier and Distribution Analysis", weight="bold", fontsize=16)
    plt.tight_layout()
    save_and_close("outlier_boxplots.png")
