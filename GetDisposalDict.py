import copy

with open("addresses.txt", 'r') as file:
    addresses = file.read().splitlines()
    addresses_list = [line.replace(',', '') for line in addresses]


BIOTONNE = "Bio+Garten - Jahrestonne - kostenpfl. Zusatzdienstleistung"
RESTMUELL = "kleine Restmülltonne"
RESTMUELLGROSS = "große Restmülltonne"
GELBERSACK = "Gelber Sack"


def adjust_container_list(disposal_list, not_1100_cont, not_240_cont):
    print("Adjusting Disposal List...\n")
    for address in disposal_list:
        streetname = next(iter(address))
        print(f"Streetname in Adjust: {streetname}")
        if streetname in not_1100_cont:
            address[streetname].pop(RESTMUELLGROSS)

        if streetname in not_240_cont:
            address[streetname].pop(RESTMUELL)

        if streetname == "Rauberstraße":
            address["Oberisling"] = copy.deepcopy(address[streetname])
            address.pop(streetname)
        elif streetname == "Dietrich-Bonhoeffer-Straße":
            address["Burgweinting"] = copy.deepcopy(address[streetname])
            address.pop(streetname)
        elif streetname == "Fischmarkt":
            address[streetname].pop("Papiertonne")
            address[streetname].pop(GELBERSACK)
        elif streetname == "Von-Seeckt-Straße Rest":
            address["Von-Seeckt"] = copy.deepcopy(address[streetname])
            address.pop(streetname)
        elif streetname == "Schlettstädter Straße":
            address["Memeler Straße"] = copy.deepcopy(address[streetname])
            address.pop(streetname)
        elif streetname == "Schwandorfer Straße Rest":
            address["Schwandorfer"] = copy.deepcopy(address[streetname])
            address.pop(streetname)
            #     elif streetname == "Lotte-Branz-Straße":
            #         address["Lotte-Branz"] = copy.deepcopy(address[streetname])
            #         address.pop(streetname)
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
                disposal_day = ".".join([date.split(".")[0].strip(), date.split(".")[1]])
                if disposal_day in str(disposal_dict.keys()):
                    if container in disposal_dict[disposal_day]:
                        disposal_dict[disposal_day][container].append(streetname)
                    else:
                        disposal_dict[disposal_day].update({container: [streetname]})
    return disposal_dict

