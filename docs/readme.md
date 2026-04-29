# Allia Health Data Engineering Exercise

## Overview
This project simulates a data pipeline for a wellness subscription business.

## Contents
- data_generator.py → generates raw CSV data
- run_schemas.sql → database schema creation
- 
- sql/analytic → analytics Monthly Revenue and Subscription Revenue
- 

## Requirements
- Python 3.9+
- pandas
- faker
- psycopg2

Install dependencies (windowns):
	py -m pip install pandas
	py -m pip install pandas
	py -m pip install psycopg2-binary

## Output
You will get:
- Structured datasets
- Revenue metrics
- Subscription insights


## How to Run

1. Generate datasets:
	 
	python data_generator.py

2. Create schemas on DB:

	python run_schemas.py

3. Load into database (Postgres example):

	python load_data.py

4. Get analytic results

	python run_analytics.py