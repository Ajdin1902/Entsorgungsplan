# -*- coding: utf-8 -*-
import pprint
from datetime import datetime
import pandas as pd

from GetDisposalDict import get_container_dict, adjust_container_list
from GetMonth import get_month_days
from WebscrapeData import get_disposal_data
from WriteWithSheety import write_sheet

pp = pprint.PrettyPrinter()

with open("addresses.txt", 'r') as file:
    addresses = file.read().splitlines()
    addresses_list = [line.replace(',', '') for line in addresses]


not_1100_cont_list = ["Rauberstraße", "Schwandorfer Straße Rest", "Brunnleite", "Dietrich-Bonhoeffer-Straße",
                      "Lotte-Branz-Straße", "Roritzerstraße"]
not_240_list = ["Fischmarkt", "Von-Seeckt-Straße Rest", "Hofmeisterstraße", "Weißenburgstraße", "Agnes-Pütreich-Straße"]

if __name__ == '__main__':
    MonthDates = get_month_days()
    DisposalListTemp = get_disposal_data(stadt=addresses_list)
    DisposalListAdjusted = adjust_container_list(DisposalListTemp, not_1100_cont=not_1100_cont_list,
                                                 not_240_cont=not_240_list)
    DisposalDict = get_container_dict(MonthDates, DisposalListAdjusted)
    print(f"This is the final Disposal Dict: {DisposalDict}")
    write_sheet(disposal_dict=DisposalDict, days=MonthDates)