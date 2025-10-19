# -*- coding: utf-8 -*-
from GetDisposalDict import get_container_dict, adjust_container_list
from GetMonth import get_month_days
from WebscrapeData import get_disposal_data
from WriteWithSheety import write_sheet

with open("addresses.txt", 'r', encoding='utf-8') as file:
    addresses_list = file.read().splitlines()

with open("240_List.txt", "r", encoding='utf-8') as file:
    not_240_list = file.read().splitlines()

with open("1100_list.txt", "r", encoding='utf-8') as file:
    not_1100_cont_list = file.read().splitlines()


if __name__ == '__main__':
    MonthDates = get_month_days()
<<<<<<< HEAD
    DisposalListTemp = get_disposal_data(stadt=addresses_list)
=======
    DisposalListTemp = get_disposal_data(stadt=addresses_list, gemeinde=gemeinden_list)
>>>>>>> 41675da (Adjusted function calls and date formats)
    DisposalListAdjusted = adjust_container_list(DisposalListTemp, not_1100_cont=not_1100_cont_list,
                                                 not_240_cont=not_240_list)
    DisposalDict = get_container_dict(MonthDates, DisposalListAdjusted)
    print(f"This is the final Disposal Dict: {DisposalDict}")
    write_sheet(disposal_dict=DisposalDict, days=MonthDates)
