from datetime import datetime
import pandas as pd


def get_month_days():
    year_selection = datetime.now().year
    month_start = datetime.now().month
    month_end = month_start + 1

    start_date = datetime.strptime(f"{year_selection}-{month_start}-1", "%Y-%m-%d")
    end_date = datetime.strptime(f"{year_selection}-{month_end}-1", "%Y-%m-%d")

    # difference between each date. D means one day
    D = 'D'

    date_list = pd.date_range(start_date, end_date, freq=D)
    print(f"Creating list of dates starting from {start_date} to {end_date}")
    print(date_list.strftime("%d.%m"))
    month_list = date_list.strftime("%d.%m")
    return month_list
