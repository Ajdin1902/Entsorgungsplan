import copy
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium import webdriver

chromes_driver_path = r"C:\Users\ChromeDriver\chromedriver.exe"
service = Service(executable_path=chromes_driver_path)
driver = webdriver.Chrome(service=service)

stadt_page = "https://www.entsorgungsdaten.de/kalender/"
gemeinde_page = "https://www.entsorgungsdaten.de/landkreiskalender/"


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
        print(f"streetname: {streetname} \n ")

        for elem in range(1, 5):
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
