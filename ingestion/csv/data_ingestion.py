"""
Ingest Instacart orders.csv into orders table in the database.

Responsibilities:
- Read raw CSV
- Validate schema
- Standardize column names
- Add ingestion metadata
- Load into raw warehouse table (append-only)

NO business transformations are performed here.
"""

# import libraries
import pandas as pd
from pathlib import Path
import logger, validation, operations, database_load, rawdata_extract
import sys

## Defining the Project Root folder
if "__file__" in globals():
    PROJECT_ROOT = Path(__file__).resolve().parents[2]
else:
    PROJECT_ROOT = Path().resolve().parents[2]  # notebook

## Enabling logs
old_stdout = sys.stdout
file_name = f'{PROJECT_ROOT}/logs/py_log' + str(logger.now()).replace(' ', '_').replace(":", "_").replace("-", "_") + '.log'
log_file = open(file_name, "w")
sys.stdout = log_file

#Data Ingestion
def data_ingestion(df_name, file_path, table_name, schema):
    csv_file_path = Path(file_path)
    df = rawdata_extract.extraction(df_name, csv_file_path)

## Schema Validation
    df = validation.validate_schema(df_name, df, schema)

## Standard Operations
    df = operations.standardization(df_name, df)

## Loading into Database
    database_load.load_data(table_name, df, PROJECT_ROOT)

# Ingesting orders.csv file
try:
    expected_schema = {
    "order_id": "int64",
    "user_id": "int64",
    "eval_set": "object",
    "order_number": "int64",
    "order_dow": "int64",
    "order_hour_of_day": "int64",
    "days_since_prior_order": "float64"
    }
    data_ingestion(df_name='Orders', file_path=str(f'{PROJECT_ROOT}/data/data/raw/orders.csv'), table_name='orders', schema=expected_schema)

except Exception as e:
    print(f"{logger.now()} | Error Occured: {str(e)}")

# Ingesting aisles.csv file
try:
    expected_schema = {
    "aisle_id": "int64",
    "aisle": "object"
    }
    data_ingestion(df_name='Aisles', file_path=str(f'{PROJECT_ROOT}/data/data/raw/aisles.csv'), table_name='aisles', schema=expected_schema)

except Exception as e:
    print(f"{logger.now()} | Error Occured: {str(e)}")

# Ingesting products.csv file
try:
    expected_schema = {
    "aisle_id": "int64",
    "product_id": "int64",
    "department_id": "int64",
    "product_name": "object"
    }
    data_ingestion(df_name='Products', file_path=str(f'{PROJECT_ROOT}/data/data/raw/products.csv'), table_name='products', schema=expected_schema)

except Exception as e:
    print(f"{logger.now()} | Error Occured: {str(e)}")

# Ingesting departments.csv file
try:
    expected_schema = {
    "department_id": "int64",
    "department": "object"
    }
    data_ingestion(df_name='Departments', file_path=str(f'{PROJECT_ROOT}/data/data/raw/departments.csv'), table_name='departments', schema=expected_schema)

except Exception as e:
    print(f"{logger.now()} | Error Occured: {str(e)}")

# Ingesting order_products_train.csv file
try:
    expected_schema = {
    "order_id": "int64",
    "product_id": "int64",
    "reordered": "int64",
    "add_to_cart_order": "int64"
    }
    data_ingestion(df_name='Order Products Train', file_path=str(f'{PROJECT_ROOT}/data/data/raw/order_products__train.csv'), table_name='order_products_train', schema=expected_schema)

except Exception as e:
    print(f"{logger.now()} | Error Occured: {str(e)}")

# Ingesting order_products_prior.csv file
try:
    expected_schema = {
    "order_id": "int64",
    "product_id": "int64",
    "reordered": "int64",
    "add_to_cart_order": "int64"
    }
    data_ingestion(df_name='Order Products Prior', file_path=str(f'{PROJECT_ROOT}/data/data/raw/order_products__prior.csv'), table_name='order_products_prior', schema=expected_schema)

except Exception as e:
    print(f"{logger.now()} | Error Occured: {str(e)}")

# Closing Log
print("Closing Log!")
log_file.close()