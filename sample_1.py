import json
import datetime

def get_weather_data():
    """
    Simulates fetching weather data for the last 7 days.
    
    Note: Most free weather APIs do not provide historical data. This function
    uses a mock dataset to demonstrate the required logic. In a real-world
    application, you would replace this with a series of API calls to a
    historical weather data provider.
    
    The data format is a list of dictionaries, where each dictionary
    represents a day's weather record.
    """
    today = datetime.date.today()
    mock_data = [
        {"date": (today - datetime.timedelta(days=6)).strftime("%Y-%m-%d"), "high_temp_c": 25, "low_temp_c": 15},
        {"date": (today - datetime.timedelta(days=5)).strftime("%Y-%m-%d"), "high_temp_c": 28, "low_temp_c": 18},
        {"date": (today - datetime.timedelta(days=4)).strftime("%Y-%m-%d"), "high_temp_c": 31, "low_temp_c": 22},
        {"date": (today - datetime.timedelta(days=3)).strftime("%Y-%m-%d"), "high_temp_c": 26, "low_temp_c": 17},
        {"date": (today - datetime.timedelta(days=2)).strftime("%Y-%m-%d"), "high_temp_c": 24, "low_temp_c": 14},
        {"date": (today - datetime.timedelta(days=1)).strftime("%Y-%m-%d"), "high_temp_c": 35, "low_temp_c": 25}, # This will be the highest temp day
        {"date": today.strftime("%Y-%m-%d"), "high_temp_c": 27, "low_temp_c": 16},
    ]
    return mock_data

def analyze_weather_data(weather_records):
    """
    Analyzes the weather records to find min/max temperatures and dates,
    and identifies temperature anomalies.
    """
    if not weather_records:
        return {
            "highest_temp": None,
            "lowest_temp": None,
            "highest_temp_date": None,
            "lowest_temp_date": None,
            "anomalies": [],
        }

    # Initialize variables with the first record
    max_temp = -float('inf')
    min_temp = float('inf')
    max_date = None
    min_date = None
    
    anomalies = []
    
    # Calculate the average high temperature to find anomalies
    total_high_temp = sum(record["high_temp_c"] for record in weather_records)
    avg_high_temp = total_high_temp / len(weather_records)

    # Loop through all records to find min/max and anomalies
    for record in weather_records:
        high_temp = record["high_temp_c"]
        low_temp = record["low_temp_c"]
        date = record["date"]

        if high_temp > max_temp:
            max_temp = high_temp
            max_date = date
        
        if low_temp < min_temp:
            min_temp = low_temp
            min_date = date
            
        # A simple anomaly check: if the high temperature is more than 5 degrees
        # above or below the average high temperature for the period.
        if abs(high_temp - avg_high_temp) > 5:
            anomalies.append(f"High temperature of {high_temp}°C on {date} is an anomaly.")

    return {
        "highest_temp": max_temp,
        "lowest_temp": min_temp,
        "highest_temp_date": max_date,
        "lowest_temp_date": min_date,
        "anomalies": anomalies,
    }

def main():
    """
    Main function to execute the weather data analysis.
    """
    print("Connecting to weather API and retrieving data for the last 7 days...\n")
    weather_records = get_weather_data()
    
    print("--- Weather Records for the Last 7 Days ---")
    for record in weather_records:
        print(f"Date: {record['date']}, High: {record['high_temp_c']}°C, Low: {record['low_temp_c']}°C")
    print("-------------------------------------------\n")

    analysis_results = analyze_weather_data(weather_records)

    print("--- Analysis Results ---")
    print(f"Highest Temperature Recorded: {analysis_results['highest_temp']}°C on {analysis_results['highest_temp_date']}")
    print(f"Lowest Temperature Recorded: {analysis_results['lowest_temp']}°C on {analysis_results['lowest_temp_date']}")
    print("\n--- Anomalies Spotted ---")
    if analysis_results["anomalies"]:
        for anomaly in analysis_results["anomalies"]:
            print(f"• {anomaly}")
    else:
        print("No significant temperature anomalies found.")
    print("--------------------------")

if __name__ == "__main__":
    main()