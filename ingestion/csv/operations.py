"""
Standard Dataframe operations are carried out here.

- Removing white spaces from column names
- Adding ingestion metadata
- Deduplication in the dataframe
"""

import logger

def standardization(df_name, df):
    print(f"{logger.now()} | Standardization Opeations Start for {df_name} dataset")
    ## Removing White Spaces from Column Names
    df.columns = [column.lower().strip() for column in df.columns]

    ## Adding ingestion timestamp and source
    df['ingest_time_stamp'] = logger.now()
    df['source'] = 'instacart_csv'

    ## Deduplication
    before = df.shape[0]
    df = df.drop_duplicates()
    after = df.shape[0]

    print(f"{logger.now()} | Standardization Completed for {df_name} dataset! Removed {before - after} duplicate rows.")
    
    return df