# Allia Health Data Simulation – Approach

## Objective
Simulate operational data for a wellness subscription business and transform it into analytics-ready datasets.

## Data Modeling
We modeled 6 core entities:
- Customers
- Products
- Subscriptions
- Orders
- Order Items
- Events (behavioral tracking)

![](images/dataset.png)

## Key Design Decisions

### 1. Hybrid Revenue Model
- Products can be one-time or subscription-based
- Enables realistic revenue analysis (MRR + transactional)
- Load full data

### 2. Event Table for AI
- Tracks user interactions (logins, purchases, cancellations)
- Future-ready for:
  - churn prediction
  - recommendation systems

### 3. Normalized Schema
- Orders separated from order_items
- Enables basket-level analytics

### 4. Time-Based Fields
- All tables include timestamps for trend analysis

## Analytics Use Cases Supported
- Revenue tracking
- Subscription growth

## Future Extensions
- Cohort retention tables
- Feature store for ML
- Real-time streaming ingestion