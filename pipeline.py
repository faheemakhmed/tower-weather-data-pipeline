import requests
import pandas as pd
from sqlalchemy import create_engine
import time
import os

def extract_weather_data():
    """Extracts weather data for Berlin from Open-Meteo API."""
    print("Step 1: Extracting data...")
    
    # URL for Berlin weather (latitude 52.52, longitude 13.41)
    url = "https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m"
    
    response = requests.get(url)
    data = response.json()
    
    # In real life, we might save this 'raw' data to a JSON file (Data Lake)
    # For now, we pass it to the next step
    return data

def transform_weather_data(raw_data):
    """Transforms JSON into a clean Pandas DataFrame."""
    print("Step 2: Transforming data...")
    
    # The API returns data in "hourly" dictionary
    hourly_data = raw_data['hourly']
    
    # Create a DataFrame (Table)
    df = pd.DataFrame({
        'time': hourly_data['time'],
        'temperature_c': hourly_data['temperature_2m']
    })
    
    # Transformation: Convert string time to actual Datetime objects
    df['time'] = pd.to_datetime(df['time'])
    
    # Transformation: Filter - Let's say we only want daytime data (simplified logic)
    # We will just keep it all for now, but this is where you'd filter nulls.
    
    print(f"Data transformed: {len(df)} rows ready.")
    return df

def load_data_to_postgres(df):
    """Loads the clean data into PostgreSQL."""
    print("Step 3: Loading data to Postgres...")
    
    db_url = os.getenv('DATABASE_URL')
    
    if not db_url:
        raise ValueError("DATABASE_URL environment variable is missing!")

    engine = create_engine(db_url)
    
    # Write data to a table named 'weather_data'
    # if_exists='replace' drops the table if it exists and creates a new one
    df.to_sql('weather_data', engine, if_exists='replace', index=False)
    
    print("Data successfully loaded to Database!")

if __name__ == "__main__":
    # Wait for DB to start up (Docker quirk)
    print("Waiting for Database to start...")
    time.sleep(5) 
    
    # Run the Pipeline
    raw_data = extract_weather_data()
    clean_data = transform_weather_data(raw_data)
    load_data_to_postgres(clean_data)