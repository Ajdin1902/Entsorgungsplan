import copy


def adjust_container_list(disposal_list, not_1100_cont, not_240_cont):
    print("Adjusting Disposal List...\n")
    for address in disposal_list:
        streetname = next(iter(address))
        print(f"Streetname in Adjust: {streetname}")
        if streetname in not_1100_cont:
            address[streetname].pop("Restmüll 1100 Liter-Behälter")

        if streetname in not_240_cont:
            address[streetname].pop("Restmüll bis 240 Liter-Tonnen")

        if streetname == "Rauberstraße":
            address["Oberisling"] = copy.deepcopy(address[streetname])
            address.pop(streetname)
        elif streetname == "Dietrich":
            address["Burgweinting"] = copy.deepcopy(address[streetname])
            address.pop(streetname)
        elif streetname == "Lotte":
            address["Lotte-Branz"] = copy.deepcopy(address[streetname])
            address.pop(streetname)
        elif streetname == "Fischmarkt":
            address[streetname].pop("Papiertonne")
            address[streetname].pop("Wertstoffsäcke")
        elif streetname == "Von":
            address["Von-Seeckt"] = copy.deepcopy(address[streetname])
            address.pop(streetname)
        elif streetname == "Schlettstädter":
            address["Memeler Straße"] = copy.deepcopy(address[streetname])
            address.pop(streetname)
    return disposal_list


def get_container_dict(dates, disposal_list):
    print("Getting container dictionary...\n")
    disposal_dict = {}
    for day in dates:
        disposal_dict[day] = {}

    for address in disposal_list:
        streetname = next(iter(address))
        cont = address[streetname]
        for container in cont.keys():
            for date in address[streetname][container]:
                disposal_day = ".".join([date.split(".")[1].strip(), date.split(".")[2]])
                if disposal_day in str(disposal_dict.keys()):
                    if container in disposal_dict[disposal_day]:
                        disposal_dict[disposal_day][container].append(streetname)
                    else:
                        disposal_dict[disposal_day].update({container: [streetname]})
    return disposal_dict

