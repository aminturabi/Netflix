import pandas as pd
import numpy as np
from src.utils import get_data_path, log_info, log_error

def clean_data():
    """
    Loads netflix_titles.csv, applies cleaning, solves anomalies,
    and returns a cleaned and processed pandas DataFrame.
    """
    # 1. Load data
    data_path = get_data_path()
    try:
        df = pd.read_csv(data_path)
        log_info(f"Loaded raw dataset of shape: {df.shape}")
    except Exception as e:
        log_error(f"Failed to load dataset from {data_path}: {e}")
        raise e

    # 2. Fix anomalies: Louis C.K. specials where duration is in rating and duration is null
    # Search for rows with rating containing 'min' and missing duration
    mismatched_mask = (df['rating'].str.contains('min', na=False)) & (df['duration'].isnull())
    num_mismatched = mismatched_mask.sum()
    if num_mismatched > 0:
        log_info(f"Fixing {num_mismatched} records where duration is stored in rating column...")
        # Copy rating to duration
        df.loc[mismatched_mask, 'duration'] = df.loc[mismatched_mask, 'rating']
        # Set rating to 'Unknown' (or NR - Not Rated)
        df.loc[mismatched_mask, 'rating'] = 'Unknown'

    # 3. Handle duplicates
    initial_shape = df.shape
    df = df.drop_duplicates()
    final_shape = df.shape
    if initial_shape[0] != final_shape[0]:
        log_info(f"Removed {initial_shape[0] - final_shape[0]} duplicate records.")

    # 4. Fill missing values safely
    df['director'] = df['director'].fillna('Unknown')
    df['cast'] = df['cast'].fillna('Unknown')
    df['country'] = df['country'].fillna('Unknown')
    df['rating'] = df['rating'].fillna('Unknown')
    
    # Fill date_added and duration with NaN so we can parse them safely
    # If duration is still null for any record, we set it to 'Unknown'
    df['duration'] = df['duration'].fillna('Unknown')

    # 5. Parse date_added to datetime
    # We will strip leading/trailing spaces and parse
    df['date_added_clean'] = df['date_added'].str.strip()
    df['date_added_dt'] = pd.to_datetime(df['date_added_clean'], errors='coerce')

    # Extract year and month added safely
    df['year_added'] = df['date_added_dt'].dt.year.astype('Int64') # Int64 supports nullable integers
    df['month_added'] = df['date_added_dt'].dt.strftime('%B')
    df['month_number_added'] = df['date_added_dt'].dt.month.astype('Int64')

    # Fill NaT components with placeholders/defaults for categorical groupings
    df['year_added_str'] = df['year_added'].astype(str).replace('<NA>', 'Unknown')
    df['month_added'] = df['month_added'].fillna('Unknown')

    # 6. Parse duration column: extract numeric values
    # e.g., '90 min' -> 90, '2 Seasons' -> 2
    def extract_numeric_duration(row):
        val = str(row['duration']).strip()
        if val == 'Unknown' or val == 'nan':
            return np.nan
        parts = val.split()
        if len(parts) > 0:
            try:
                return int(parts[0])
            except ValueError:
                return np.nan
        return np.nan

    df['duration_num'] = df.apply(extract_numeric_duration, axis=1)
    
    # Segment duration based on Movie vs TV Show
    # Movies get duration in minutes
    df['duration_minutes'] = np.where(df['type'] == 'Movie', df['duration_num'], np.nan)
    # TV Shows get duration in seasons
    df['duration_seasons'] = np.where(df['type'] == 'TV Show', df['duration_num'], np.nan)

    log_info(f"Data cleaning completed. Cleaned dataset shape: {df.shape}")
    return df

def split_and_explode(df, column, separator=', '):
    """
    Splits a column containing comma-separated strings (like multiple countries or genres)
    and explodes the DataFrame so each individual item is in its own row.
    Removes whitespace around items.
    """
    # Create a copy to avoid SettingWithCopyWarning
    df_copy = df.copy()
    # Fill missing or placeholder values before splitting
    df_copy[column] = df_copy[column].fillna('Unknown')
    
    # Split the column by separator
    df_copy[column] = df_copy[column].apply(lambda x: [item.strip() for item in str(x).split(separator)] if pd.notnull(x) else ['Unknown'])
    
    # Explode the list column into separate rows
    exploded_df = df_copy.explode(column)
    
    return exploded_df
