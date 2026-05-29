# Olist Dataset — Schema Summary


## customers

**Rows:** 99,441  |  **Columns:** 5

| Column | Dtype | Nulls | Null % | Notes |
|--------|-------|-------|--------|-------|
| `customer_id` | str | 0 | 0.0% | Links to customers table |
| `customer_unique_id` | str | 0 | 0.0% | True unique customer (customer_id changes per order) |
| `customer_zip_code_prefix` | int64 | 0 | 0.0% | First 5 digits of zip — links to geolocation |
| `customer_city` | str | 0 | 0.0% | Customer city name |
| `customer_state` | str | 0 | 0.0% | 2-letter state code (BR) |

## geolocation

**Rows:** 1,000,163  |  **Columns:** 5

| Column | Dtype | Nulls | Null % | Notes |
|--------|-------|-------|--------|-------|
| `geolocation_zip_code_prefix` | int64 | 0 | 0.0% |  |
| `geolocation_lat` | float64 | 0 | 0.0% |  |
| `geolocation_lng` | float64 | 0 | 0.0% |  |
| `geolocation_city` | str | 0 | 0.0% |  |
| `geolocation_state` | str | 0 | 0.0% |  |

## order_items

**Rows:** 112,650  |  **Columns:** 7

| Column | Dtype | Nulls | Null % | Notes |
|--------|-------|-------|--------|-------|
| `order_id` | str | 0 | 0.0% | Unique order identifier (PK) |
| `order_item_id` | int64 | 0 | 0.0% |  |
| `product_id` | str | 0 | 0.0% | Links to products table |
| `seller_id` | str | 0 | 0.0% | Links to sellers table |
| `shipping_limit_date` | str | 0 | 0.0% | Deadline for seller to hand to carrier |
| `price` | float64 | 0 | 0.0% | Item price in BRL |
| `freight_value` | float64 | 0 | 0.0% | Shipping cost in BRL |

## payments

**Rows:** 103,886  |  **Columns:** 5

| Column | Dtype | Nulls | Null % | Notes |
|--------|-------|-------|--------|-------|
| `order_id` | str | 0 | 0.0% | Unique order identifier (PK) |
| `payment_sequential` | int64 | 0 | 0.0% | Installment number (1 = first payment) |
| `payment_type` | str | 0 | 0.0% | credit_card / boleto / voucher / debit_card |
| `payment_installments` | int64 | 0 | 0.0% | Number of installments chosen |
| `payment_value` | float64 | 0 | 0.0% | Amount paid in BRL |

## reviews

**Rows:** 99,224  |  **Columns:** 7

| Column | Dtype | Nulls | Null % | Notes |
|--------|-------|-------|--------|-------|
| `review_id` | str | 0 | 0.0% |  |
| `order_id` | str | 0 | 0.0% | Unique order identifier (PK) |
| `review_score` | int64 | 0 | 0.0% | 1–5 star rating from customer |
| `review_comment_title` | str | 87,656 | 88.3% | Optional short title (often null) |
| `review_comment_message` | str | 58,247 | 58.7% | Optional free-text comment (often null) |
| `review_creation_date` | str | 0 | 0.0% | When review form was sent to customer |
| `review_answer_timestamp` | str | 0 | 0.0% | When customer submitted the review |

## orders

**Rows:** 99,441  |  **Columns:** 8

| Column | Dtype | Nulls | Null % | Notes |
|--------|-------|-------|--------|-------|
| `order_id` | str | 0 | 0.0% | Unique order identifier (PK) |
| `customer_id` | str | 0 | 0.0% | Links to customers table |
| `order_status` | str | 0 | 0.0% | delivered / shipped / canceled / etc. |
| `order_purchase_timestamp` | str | 0 | 0.0% | When customer placed the order |
| `order_approved_at` | str | 160 | 0.2% | Payment approval timestamp |
| `order_delivered_carrier_date` | str | 1,783 | 1.8% | When handed to carrier |
| `order_delivered_customer_date` | str | 2,965 | 3.0% | When customer received it |
| `order_estimated_delivery_date` | str | 0 | 0.0% | Estimated delivery shown at purchase |

## products

**Rows:** 32,951  |  **Columns:** 9

| Column | Dtype | Nulls | Null % | Notes |
|--------|-------|-------|--------|-------|
| `product_id` | str | 0 | 0.0% | Links to products table |
| `product_category_name` | str | 610 | 1.9% | Category in Portuguese — join category_translation for English |
| `product_name_lenght` | float64 | 610 | 1.9% | Character count of product name (note: typo in source) |
| `product_description_lenght` | float64 | 610 | 1.9% | Character count of description (note: typo in source) |
| `product_photos_qty` | float64 | 610 | 1.9% | Number of product photos |
| `product_weight_g` | float64 | 2 | 0.0% | Weight in grams |
| `product_length_cm` | float64 | 2 | 0.0% | Length in cm |
| `product_height_cm` | float64 | 2 | 0.0% | Height in cm |
| `product_width_cm` | float64 | 2 | 0.0% | Width in cm |

## sellers

**Rows:** 3,095  |  **Columns:** 4

| Column | Dtype | Nulls | Null % | Notes |
|--------|-------|-------|--------|-------|
| `seller_id` | str | 0 | 0.0% | Links to sellers table |
| `seller_zip_code_prefix` | int64 | 0 | 0.0% |  |
| `seller_city` | str | 0 | 0.0% |  |
| `seller_state` | str | 0 | 0.0% |  |

## category_translation

**Rows:** 71  |  **Columns:** 2

| Column | Dtype | Nulls | Null % | Notes |
|--------|-------|-------|--------|-------|
| `product_category_name` | str | 0 | 0.0% | Category in Portuguese — join category_translation for English |
| `product_category_name_english` | str | 0 | 0.0% |  |