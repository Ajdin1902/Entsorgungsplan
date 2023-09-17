from datetime import datetime
import numpy as np


today = datetime.now()
today_format = today.strftime("%A, the %d.%m")
print(today)
print(today_format)


def get_month_days():
    # Get Weekday
    today = datetime.now().day
    current_month = datetime.now().month
    current_year = datetime.now().year
    next_month = current_month + 1

    if 20 < today <= 31:
        current_month = current_month + 1
        next_month = next_month + 1

    if len(str(next_month)) == 1:
        current_month = "0" + str(current_month)
        next_month = "0" + str(next_month)
    elif len(str(current_month)) == 1 and len(str(next_month)) == 2:
        current_month = "0" + str(current_month)

    if current_month == 12:
        next_year = current_year + 1
        next_month = "01"
        month_days = (np.arange(f'{current_year}-{current_month}', f'{next_year}-{next_month}',
                                dtype='datetime64[D]')).tolist()

    month_days = (np.arange(f'{current_year}-{current_month}', f'{current_year}-{next_month}',
                            dtype='datetime64[D]')).tolist()

    month_list = [day.strftime("%d.%m") for day in month_days]
    print(month_list)
    return month_list
