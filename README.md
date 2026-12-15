# Data Analytics Starter Project

A practical data analytics project using **Python, SQL, SQLite and pandas**.

The project explores customer and order data from a sample online shop. It demonstrates a basic analytics workflow, from querying a relational database to calculating business metrics and creating visualizations.

## Project Overview

The goal is to analyze customer behavior and sales performance using a locally stored SQLite database.

The project covers data retrieval, analysis, data quality checks and visualization.

## Tech Stack

- **Python** – Main programming language
- **SQL** – Data querying and aggregation
- **SQLite** – Relational database
- **pandas** – Data manipulation and analysis
- **Matplotlib** – Data visualization
- **Git** – Version control

## Analyses

The project includes the following analyses:

- Customer distribution by city
- Revenue by city
- Revenue by customer
- Daily revenue development
- Monthly revenue development
- Average and median order value
- Identification of the highest-revenue day
- Basic data quality checks

## Visualizations

### Customers per City

![Customers per City](data/customers_per_city.png)

### Revenue per City

![Revenue per City](data/revenue_per_city.png)

### Daily Revenue

![Daily Revenue](data/revenue_per_day.png)

### Monthly Revenue

![Monthly Revenue](data/revenue_per_month.png)

## Project Structure

```text
data-analytics-starter/
├── data/       # Generated charts and local database
├── sql/        # SQL queries and database scripts
├── src/        # Analysis, database and visualization modules
├── main.py     # Project entry point
└── requirements.txt
```

## Getting Started

### Requirements

- Python 3.x
- pip

### Installation

Clone the repository:

```bash
git clone https://github.com/byteworks-dev/data-analytics-starter.git
cd data-analytics-starter
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

## Project Goals

This project is part of my practical learning journey in data analytics.

It helps me develop and demonstrate skills in:

- SQL and relational databases
- Python-based data analysis
- Data manipulation with pandas
- Data visualization
- Data quality and validation

The project uses an example online shop dataset and is intended as a learning and portfolio project.