import copy
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

from GetDisposalDict import adjust_container_list, get_container_dict
from GetMonth import get_month_days
from WriteWithSheety import write_sheet

chrome_options = Options()
chrome_options.add_experimental_option("detach", False)
chromes_driver_path = r"C:\Users\ChromeDriver\chromedriver.exe"

driver = webdriver.Chrome(chromes_driver_path)

# driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

stadt_page = "https://www.entsorgungsdaten.de/kalender/"
gemeinde_page = "https://www.entsorgungsdaten.de/landkreiskalender/"

extra_run = ["Von-Seeckt", "Lotte-Branz", "Dietrich", "Brunnleite", "Rauberstra", "Roritzerstra",
             "Schwandorfer", "Hofmeisterstra", "enburgstra"]


def get_disposal_solution_list(stadt, gemeinde):
    disposal_list = get_disposal_data(stadt, gemeinde)
    # solution_list_city = disposal_dict_city
    #
    # disposal_dict_region = get_disposal_data(gemeinde_page, )
    # solution_list_region = disposal_dict_region
    #
    # solution_list = solution_list_city + solution_list_region

    print(f"From Solution List from get_disposal_solution_list: \n \n"
          f"{disposal_list}")
    return disposal_list


def get_disposal_data(stadt, gemeinde):
    try:
        driver.get(url="https://www.entsorgungsdaten.de/kalender/")
    except ConnectionError:
        print("No Connection")

    print(f"Getting Stadt Data...")
    solution_list = []
    disposal_dict = {}

    for name in stadt:
        disposal_dict.clear()
        driver.find_element(by=By.XPATH, value=f"//a[contains(text(), '{name}')]").click()
        streetname = driver.find_element(by=By.XPATH, value="//*[@id='contain']/div[2]/h1")
        streetname = [streetname.text.split("-")[1].split(" ")[1]]
        print(f"streetname: {streetname} \n \n \n ")
        range_1 = 1
        if name in extra_run:
            range_2 = 5
        else:
            range_2 = 4

        for elem in range(range_1, range_2):
            # = Containernamen
            garbage_bin = driver.find_element(by=By.XPATH,
                                              value=f"//*[@id='contain']/div[2]/form/div[1]/h2[{elem}]")
            # = Entsorgungsdatum
            date = driver.find_elements(by=By.XPATH, value=f"//*[@id='contain']/div[2]/form/div[1]/dl[{elem}]/dd")
            disposal_dict[garbage_bin.text] = [data.text for data in date]

        disposal_dict_deepcopy = copy.deepcopy(disposal_dict)
        disposal_dict_deepcopy = disposal_dict_deepcopy.fromkeys(streetname, disposal_dict_deepcopy)
        solution_list.append(disposal_dict_deepcopy)
        driver.back()

    disposal_dict.clear()
    for cityname in gemeinde:
        try:
            driver.get(url="https://www.entsorgungsdaten.de/landkreiskalender/")
        except ConnectionError:
            print("No Connection")

        driver.find_element(by=By.XPATH, value=f"//a[contains(text(), '{cityname}')]").click()
        streetname = driver.find_element(by=By.XPATH, value="//*[@id='contain']/div[2]/h1")
        streetname = [streetname.text.split(" ")[-1]]
        for elem in range(1, 4, 2):
            # = Containernamen
            garbage_bin = driver.find_element(by=By.XPATH,
                                              value=f"//*[@id='contain']/div[2]/form/div[1]/h2[{elem}]")
            # = Entsorgungsdatum
            date = driver.find_elements(by=By.XPATH, value=f"//*[@id='contain']/div[2]/form/div[1]/dl[{elem}]/dd")
            disposal_dict[garbage_bin.text] = [data.text for data in date]

        disposal_dict_region_deepcopy = copy.deepcopy(disposal_dict)
        disposal_dict_region_deepcopy = disposal_dict_region_deepcopy.fromkeys(streetname, disposal_dict_region_deepcopy)
        solution_list.append(disposal_dict_region_deepcopy)
        driver.back()

    return solution_list
