# API Flatten ETL Pipeline

## Project Overview
ETL pipeline for flattening nested API responses using pandas.

## Quick Setup
```bash
# Clone and setup
git clone https://github.com/YOUR-USERNAME/api-flatten-etl.git
cd api-flatten-etl

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run pipeline
python3 api_flatten_pipeline.py
```

## Features
- API data extraction
- JSON flattening with pandas
- Data normalization
- SQLite database storage

## Requirements
- Python 3.8+
- pandas
- requests
- sqlite3

## Database Output
- File: Generated database file
- View with SQLite Viewer in VS Code