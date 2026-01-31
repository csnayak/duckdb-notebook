# Data Dictionary

## Overview
This document describes the structure and contents of datasets used in this analytics project.

## Tables

### customers
Customer master data

| Column          | Type    | Description                      | Example            |
| --------------- | ------- | -------------------------------- | ------------------ |
| customer_id     | INTEGER | Unique customer identifier       | 12345              |
| name            | VARCHAR | Customer full name               | "John Doe"         |
| email           | VARCHAR | Customer email address           | "john@example.com" |
| created_date    | DATE    | Account creation date            | 2024-01-15         |
| total_purchases | DECIMAL | Lifetime purchase value          | 1234.56            |
| status          | VARCHAR | Account status (active/inactive) | "active"           |

**Source**: `data/raw/customers.csv`  
**Updated**: Daily  
**Owner**: Analytics Team

---

### orders
Transaction records

| Column       | Type      | Description              | Example             |
| ------------ | --------- | ------------------------ | ------------------- |
| order_id     | INTEGER   | Unique order identifier  | 98765               |
| customer_id  | INTEGER   | Foreign key to customers | 12345               |
| order_date   | TIMESTAMP | Order timestamp          | 2024-01-15 10:30:00 |
| total_amount | DECIMAL   | Order total              | 99.99               |
| status       | VARCHAR   | Order status             | "completed"         |
| items_count  | INTEGER   | Number of items          | 3                   |

**Source**: `data/raw/orders.csv`  
**Updated**: Real-time  
**Owner**: Operations Team

---

### products
Product catalog

| Column     | Type    | Description               | Example       |
| ---------- | ------- | ------------------------- | ------------- |
| product_id | INTEGER | Unique product identifier | 555           |
| name       | VARCHAR | Product name              | "Widget Pro"  |
| category   | VARCHAR | Product category          | "Electronics" |
| price      | DECIMAL | Current price             | 49.99         |
| in_stock   | BOOLEAN | Availability              | true          |

**Source**: `data/raw/products.csv`  
**Updated**: Daily  
**Owner**: Product Team

---

## Data Quality Notes

### Missing Values
- `customers.email`: ~2% missing (legacy accounts)
- `orders.items_count`: Defaults to 1 if NULL

### Data Types
- All dates stored in UTC
- Prices in USD with 2 decimal precision
- Boolean values: TRUE/FALSE

### Known Issues
- Order dates before 2023-01-01 may have timezone inconsistencies
- Customer names may contain special characters

## Relationships

```
customers (1) ----< (N) orders
products (1) ----< (N) order_items
```

## Usage Guidelines

1. Always filter by date ranges for performance
2. Use `customer_id` for joining tables
3. Check `status` fields before aggregations
4. Handle NULL values explicitly in queries

## Contact

For data issues or questions, contact: analytics@yourcompany.com
