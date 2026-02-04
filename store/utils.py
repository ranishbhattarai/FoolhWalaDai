from datetime import datetime, timedelta


def get_available_delivery_dates():
    """
    Generate 5 available delivery dates, skipping Sundays.
    Implements 1:00 PM cut-off logic: orders after 1 PM start from day after tomorrow.
    """
    now = datetime.now()
    
    # Check if current time is after 1:00 PM (13:00)
    if now.hour >= 13:
        # After cut-off: start from day after tomorrow
        start_date = now.date() + timedelta(days=2)
    else:
        # Before cut-off: start from tomorrow
        start_date = now.date() + timedelta(days=1)
    
    dates = []
    current_date = start_date
    
    # Generate 5 delivery dates, skipping Sundays (weekday() == 6)
    while len(dates) < 5:
        if current_date.weekday() != 6:  # Skip Sunday
            dates.append({
                'date': current_date,
                'formatted': current_date.strftime('%B %d, %Y'),
                'value': current_date.strftime('%Y-%m-%d')
            })
        current_date += timedelta(days=1)
    
    return dates


def get_earliest_delivery_date():
    """
    Get the earliest delivery date based on cut-off time.
    """
    dates = get_available_delivery_dates()
    return dates[0] if dates else None
