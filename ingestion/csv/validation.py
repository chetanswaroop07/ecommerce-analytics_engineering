"""
Schema validation operations are carried out here.

- Checking the availability of column names 
- Validating the data types
"""

import logger

def validate_schema(df_name, df, expected_schema):
    print(f"{logger.now()} | Starting Schema Validation for {df_name} dataset!")
    for column, dtype in expected_schema.items():
        if column not in df.columns:
            raise ValueError(f"Missing Column: {column}")
        if str(df[column].dtype) != dtype:
            raise ValueError(f"Incorrect Column Schema: Expected {dtype} but got {str(df[column].dtype)}")
    
    print(f"{logger.now()} | Schema Validation Successful for {df_name} dataset!")

    return df