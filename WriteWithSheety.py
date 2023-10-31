from datetime import datetime

import requests
import json

from GetMonth import get_month_days

SHEETY_POST = "https://api.sheety.co/4addbbf1b27cef20c76905fe18082bda/container/sheet1"
SHEETY_GET = "https://api.sheety.co/4addbbf1b27cef20c76905fe18082bda/container/sheet1"

RestmuellSmall = "Restmüll bis 240 Liter-Tonnen"
RestmuellNormal = "Restmüll"
RestmuellBig = "Restmüll 1100 Liter-Behälter"

Papiertonne = "Papiertonne"
Wertstoff = "Wertstoffsäcke"


def translate_weekday(weekday):
    translation_dict = {
        "Sunday": "Sonntag",
        "Monday": "Montag",
        "Tuesday": "Dienstag",
        "Wednesday": "Mittwoch",
        "Thursday": "Donnerstag",
        "Friday": "Freitag",
        "Saturday": "Samstag"
    }

    wochentag = translation_dict[weekday]
    return wochentag


def write_sheet(days, disposal_dict):
    print("Writing in Sheety... \n")
    today = datetime.now()
    for index, day in enumerate(days):
        dayDate = today.replace(day=int(day.split(".")[0]), month=int(day.split(".")[1]))
        day_format = datetime.strftime(dayDate, "%A, %d.%m")
        print(f"Length of Days: {len(days)}")
        if (index + 2) <= len(days):
            print(f"Index: {index}")
            day_name = translate_weekday(day_format.split(",")[0])
            day_date = day_format.split(", ")[1]
            day_format = day_name + ", " + day_date
            next_day = days[index + 1]
            if day_name == "Sonntag" and "Fischmarkt" not in disposal_dict[next_day][RestmuellBig]:
                disposal_dict[next_day].update({RestmuellNormal: ["Fischmarkt"]})
            if day_name == "Montag":
                disposal_dict[next_day].update({RestmuellNormal: ["Hofmeisterstra, Agnes"]})
            sheet_inputs = {
                "sheet1": {
                    "date": day_format,
                    "restraus": " ".join(
                        [" ".join(disposal_dict[next_day].get(RestmuellSmall, "")),
                         " ".join(disposal_dict[next_day].get(RestmuellNormal, "")),
                         " ".join(disposal_dict[next_day].get(RestmuellBig, ""))]),
                    "restrein": " ".join(
                        [" ".join(disposal_dict[day].get(RestmuellSmall, "")),
                         " ".join(disposal_dict[day].get(RestmuellNormal, "")),
                         " ".join(disposal_dict[day].get(RestmuellBig, ""))]),
                    "papierraus": " ".join(disposal_dict[next_day].get(Papiertonne, "")),
                    "papierrein": " ".join(disposal_dict[day].get(Papiertonne, "")),
                    "wertraus": " ".join(disposal_dict[next_day].get(Wertstoff, "")),
                    "wertrein": " ".join(disposal_dict[day].get(Wertstoff, ""))
                }
            }

            print(sheet_inputs["sheet1"].values())
            sheet_response = requests.post(url=SHEETY_POST, json=sheet_inputs)
            sheet_response.raise_for_status()
            print(f"Sheet inputs: {sheet_inputs}")


def delete_data(rows):
    for row in rows:
        requests.delete(
            url=f"https://api.sheety.co/4addbbf1b27cef20c76905fe18082bda/container/sheet1/{row}")
    print("Object deleted.")
