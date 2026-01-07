"""
Loading the data into the Database is carried out here.

- Removing white spaces from column names
- Adding ingestion metadata
- Deduplication in the dataframe
"""

import logger 
import duckdb as ddb

def load_data(table_name, df, project_root):
    print(f"{logger.now()} | Ingesting Dataframe into the database table '{table_name}'")
    with ddb.connect(f'{project_root}/data/data/ecommerce_analytics.db') as conn:
        conn.register("temp_df", df)
        conn.execute(f"""
        CREATE OR REPLACE TABLE {table_name} AS
        SELECT * FROM temp_df
    """)
    print(f"{logger.now()} | Successfully ingested DataFrame into the database table '{table_name}'!")