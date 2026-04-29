# Grocery Reorder Behavior Analysis

## Executive Summary

This project analyzes grocery shopping behavior using order-level, product-level, aisle-level, and department-level data. It is framed as a retail analytics system rather than a standalone exploratory notebook.

The goal is to identify when customers shop, which products dominate baskets, which items are frequently reordered, and which departments or aisles create repeat demand.

## Business Problem

A grocery retailer needs to understand customer purchasing patterns in order to improve merchandising, inventory planning, product placement, and retention strategy.

The central questions are:

- When do customers place orders?
- Which products are purchased most often?
- Which products are most likely to be reordered?
- Which aisles and departments drive repeat behavior?
- What does basket size reveal about shopping behavior?

## Technical Objective

Build a clean, reproducible analytics workflow that joins multiple transactional tables and produces actionable retail behavior insights.

## Dataset

The project uses five relational CSV tables:

| File | Description |
|---|---|
| `instacart_orders.csv` | Order-level data: user, order sequence, day, hour, days since prior order |
| `order_products.csv` | Product lines inside each order, including cart position and reorder flag |
| `products.csv` | Product catalog |
| `aisles.csv` | Aisle lookup table |
| `departments.csv` | Department lookup table |

All files use semicolon delimiters and are loaded from the `data/` folder.

## Methodology

### 1. Data Loading and Validation

The workflow loads all source tables, validates expected columns, checks duplicates, and normalizes numeric fields.

### 2. Data Integration

Order-product lines are enriched with:

- product names
- aisles
- departments
- order timing variables
- customer identifiers

This creates a single analytical table suitable for basket and reorder analysis.

### 3. Shopping Timing Analysis

Orders are grouped by day of week and hour of day to identify demand cycles and peak shopping windows.

### 4. Basket Analysis

The project estimates basket size by counting products per order and summarizes its distribution.

### 5. Product Demand Analysis

Products are ranked by purchase frequency. This identifies the products with the highest transactional footprint.

### 6. Reorder Behavior Analysis

Products, aisles, and departments are ranked by reorder rate. This distinguishes frequently purchased items from items that actually drive repeat behavior.

## Results

The analysis produces:

- order volume by hour and day
- basket size distribution
- top purchased products
- top reordered products
- reorder rates by aisle and department
- integrated order-product analytical dataset

## Insights

Typical grocery behavior tends to show strong concentration around repeat staples. High reorder products often represent habitual consumption, while high purchase-count products may reflect broad popularity.

The distinction matters: frequency identifies demand volume, while reorder rate identifies retention and habit strength.

## Impact

This project can support:

- inventory planning
- product placement
- reorder prediction strategy
- retention campaigns
- aisle-level merchandising
- customer lifecycle analysis

## Repository Structure

```text
grocery-reorder-behavior-analysis/
├── data/
├── notebooks/
│   ├── project_EN.ipynb
│   └── project_ES.ipynb
├── src/
│   └── analysis.py
├── reports/
│   └── figures/
├── README.md
├── README_EN.md
├── README_ES.md
├── docs/
├── requirements.txt
└── .gitignore
```

## How to Run

```bash
pip install -r requirements.txt
jupyter notebook notebooks/project_EN.ipynb
```

## Next Steps

1. Add product association rules.
2. Build a reorder prediction model.
3. Segment customers by basket behavior.
4. Add retention-oriented customer features.
5. Deploy a dashboard for category managers.
