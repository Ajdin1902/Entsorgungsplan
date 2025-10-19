from datetime import datetime, timedelta
import requests

SHEETY_POST = "https://api.sheety.co/4addbbf1b27cef20c76905fe18082bda/container/sheet1"
SHEETY_GET = "https://api.sheety.co/4addbbf1b27cef20c76905fe18082bda/container/sheet1"

RestmuellSmall = "kleine Restmülltonne"
RestmuellBig = "große Restmülltonne"
Papiertonne = "Papiertonne"
Wertstoff = "Gelber Sack"
Biotonne = "Biotonne"

day_exceptions_list = ["Sonntag", "Donnerstag"]

translation_dict = {
    "Sunday": "Sonntag",
    "Monday": "Montag",
    "Tuesday": "Dienstag",
    "Wednesday": "Mittwoch",
    "Thursday": "Donnerstag",
    "Friday": "Freitag",
    "Saturday": "Samstag"
}


def write_sheet(days, disposal_dict):
    print("Writing in Sheety... \n")
<<<<<<< HEAD
    print(f"Length of Days: {len(days)}")
=======
    today = datetime.now()
>>>>>>> 41675da (Adjusted function calls and date formats)
    for index, day in enumerate(days):
        dayDate = datetime.strptime(day, "%d.%m.%Y")
        day_format = datetime.strftime(dayDate, "%A, %d.%m")
        print(f"Length of Days: {len(days)}")
        if (index + 2) <= len(days):
            print(f"Index: {index}")
<<<<<<< HEAD
            day_name = translation_dict[day_format.split(",")[0]]
=======
            day_name = translate_weekday(day_format.split(",")[0])
>>>>>>> 41675da (Adjusted function calls and date formats)
            day_date = day_format.split(", ")[1]
            day_name_end = day_name + ", " + day_date
            next_day = days[index + 1]
<<<<<<< HEAD
            if day_name in day_exceptions_list:
                add_street_exceptions(day_name, next_day, disposal_dict)
=======
            if day_name == "Sonntag" and "Fischmarkt" not in disposal_dict[next_day][RestmuellBig]:
                disposal_dict[next_day].update({RestmuellNormal: ["Fischmarkt"]})
>>>>>>> 41675da (Adjusted function calls and date formats)
            sheet_inputs = {
                "sheet1": {
                    "date": day_name_end,
                    "restraus": " ".join(
                        [" ".join(disposal_dict[next_day].get(RestmuellSmall, "")),
                         " ".join(disposal_dict[next_day].get(RestmuellBig, ""))]),
                    "restrein": " ".join(
                        [" ".join(disposal_dict[day].get(RestmuellSmall, "")),
                         " ".join(disposal_dict[day].get(RestmuellBig, ""))]),
                    "papierraus": " ".join(disposal_dict[next_day].get(Papiertonne, "")),
                    "papierrein": " ".join(disposal_dict[day].get(Papiertonne, "")),
                    "wertraus": " ".join(disposal_dict[next_day].get(Wertstoff, "")),
                    "wertrein": " ".join(disposal_dict[day].get(Wertstoff, ""))
                }
            }
            print(sheet_inputs["sheet1"].values())
            rowEntry = 0
            for key in sheet_inputs["sheet1"]:
                if not sheet_inputs["sheet1"][key] or sheet_inputs["sheet1"][key] == ' ':
                    continue
                rowEntry += 1

<<<<<<< HEAD
            if rowEntry <= 1:
                continue

            sheet_response = requests.post(url=SHEETY_POST, json=sheet_inputs)
            sheet_response.raise_for_status()
            print(f"Sheet inputs: {sheet_inputs}\n")

    print("Done")
=======
            print(sheet_inputs["sheet1"].values())
          # sheet_response = requests.post(url=SHEETY_POST, json=sheet_inputs)
          # sheet_response.raise_for_status()
            print(f"Sheet inputs: {sheet_inputs}")
>>>>>>> 41675da (Adjusted function calls and date formats)


def delete_data(rows):
    for row in rows:
        requests.delete(
            url=f"https://api.sheety.co/4addbbf1b27cef20c76905fe18082bda/container/sheet1/{row}")
    print("Object deleted.")


def add_street_exceptions(day_name, next_day, disposal_Dictionary):
    if day_name == "Sonntag":
        if RestmuellBig in disposal_Dictionary[next_day].keys():
            disposal_Dictionary[next_day][RestmuellBig].append("Fischmarkt")
        else:
            disposal_Dictionary[next_day][RestmuellBig] = list(["Fischmarkt"])

    elif day_name == "Donnerstag":
        if RestmuellBig in disposal_Dictionary[next_day].keys():
            disposal_Dictionary[next_day][RestmuellBig].append("Strassackerweg")
        else:
            disposal_Dictionary[next_day][RestmuellBig] = list(["Strassackerweg"])




















