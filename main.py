# -*- coding: utf-8 -*-
import pprint

from GetDisposalDict import get_container_dict, adjust_container_list
from GetMonth import get_month_days
from WebscrapeData import get_disposal_solution_list
from WriteWithSheety import write_sheet

pp = pprint.PrettyPrinter()

with open("addresses.txt", 'r') as file:
    addresses = file.read().splitlines()
    addresses_list = [line.replace(',', '') for line in addresses]

with open("gemeinde.txt", 'r') as file:
    gemeinde_namen = file.read().splitlines()
    gemeinden_list = [line.replace(',', '') for line in gemeinde_namen]


not_1100_cont_list = ["Rauberstraße", "Schwandorfer", "Brunnleite", "Dietrich", "Lotte",
                      "Roritzerstraße"]
not_240_list = ["Fischmarkt", "Von", "Hofmeisterstraße", "Weißenburgstraße"]

if __name__ == '__main__':
    MonthDates = get_month_days()
    DisposalListTemp = get_disposal_solution_list(stadt=addresses_list, gemeinde=gemeinden_list)
    DisposalListAdjusted = adjust_container_list(DisposalListTemp, not_1100_cont=not_1100_cont_list,
                                                 not_240_cont=not_240_list)
    DisposalDict = get_container_dict(MonthDates, DisposalListAdjusted)
    write_sheet(disposal_dict=DisposalDict, days=MonthDates)
