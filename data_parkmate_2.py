# data.py
import pandas as pd
from datetime import datetime 
from parkmate_2 import ensure_csv_exists_2, CSV_FILE2   # Import backend CSV function and path

# Ensure the Total log CSV exists before reading
ensure_csv_exists_2()

def load_data():

    # Ensure CSV exists (in case it was deleted after startup)
    ensure_csv_exists_2()

    # Read the CSV
    df = pd.read_csv(CSV_FILE2)

    # Handle empty CSV gracefully
    if df.empty:
        return {
            "Total": 0,
            "Daily": 0,
            "Weekly": 0,
            "Monthly": 0,
            "Count by Type": {},
            "Count by Type Today": {}
        }

    # Convert Entry_time to datetime objects (dd/mm/YYYY HH:MM:SS)
    df["Entry_time"] = pd.to_datetime(df["Entry_time"], format="%d/%m/%Y %H:%M:%S")

    # Current time
    now = pd.Timestamp(datetime.now())

    # -----------------------------------------
    # DAILY RESET LOGIC USING DELTA
    # -----------------------------------------

    # Date of the last entry in the CSV
    last_entry_date = df["Entry_time"].iloc[-1].date()

    # Days difference between last entry and today
    delta_days = (now.date() - last_entry_date).days

    # If delta >= 1 → new day → daily stats must reset
    if delta_days >= 1:
        daily_entries = pd.DataFrame(columns=df.columns)   # empty DataFrame for today
    else:
        daily_entries = df[df["Entry_time"].dt.date == now.date()]

    # -----------------------------------------
    # SIMPLE DAILY COUNT
    #------------------------------------------

    day_count = len(daily_entries)

    # -----------------------------------------
    # SIMPLE WEEKLY COUNT (Monday to Today)
    # -----------------------------------------

    # Monday of current week
    start_of_week = now - pd.Timedelta(days=now.weekday())

    week_count = len(df[df["Entry_time"] >= start_of_week])

    # -----------------------------------------
    # SIMPLE MONTHLY COUNT
    # -----------------------------------------

    month_count = len(df[
        (df["Entry_time"].dt.month == now.month) &
        (df["Entry_time"].dt.year == now.year)
    ])

    # -----------------------------------------
    # TYPE COUNTS
    # -----------------------------------------

    # Count of each type (all time)
    type_counts_total = df["Type"].value_counts().to_dict()

    # Count of each type today (resets if new day)
    type_counts_daily = daily_entries["Type"].value_counts().to_dict()

    # -----------------------------------------
    # RETURN RESULTS AS A DICTIONARY
    # -----------------------------------------

    return {
        "Total": len(df),
        "Daily": day_count,
        "Weekly": week_count,
        "Monthly": month_count,
        "Count by Type": type_counts_total,
        "Count by Type Today": type_counts_daily
    }
