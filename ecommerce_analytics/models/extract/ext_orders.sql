WITH source AS(
    SELECT *
    FROM orders
),

renamed_table AS(
    SELECT order_id,
        user_id as customer_id,
        order_number,
        order_dow,
        order_hour_of_day,
        days_since_prior_order
    FROM source
)

SELECT *
FROM renamed_table