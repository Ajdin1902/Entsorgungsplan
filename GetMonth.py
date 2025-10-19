<<<<<<< HEAD
from datetime import datetime, timedelta
import pandas as pd
=======
from datetime import datetime
import numpy as np
>>>>>>> 41675da (Adjusted function calls and date formats)


def get_month_days():

    first_of_month = (datetime.now() + timedelta(days=29)).replace(day=1)
    month_start = first_of_month.month
    year_start = first_of_month.year

    first_of_next_month = (first_of_month + timedelta(days=32)).replace(day=1)
    month_end = first_of_next_month.month
    year_end = first_of_next_month.year

    start_date = datetime.strptime(f"{year_start}-{month_start}-1", "%Y-%m-%d")
    end_date = datetime.strptime(f"{year_end}-{month_end}-1", "%Y-%m-%d")

    # difference between each date. D means one day
    D = 'D'

    date_list = pd.date_range(start_date, end_date, freq=D)
    print(f"Creating list of dates starting from {start_date} to {end_date}")
    month_list = date_list.strftime("%d.%m.%Y")
    print(month_list)
    return month_list
