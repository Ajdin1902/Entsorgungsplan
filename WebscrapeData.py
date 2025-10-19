import copy
import time

import selenium
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from datetime import datetime

service = Service()
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=service, options=options)

# chromes_driver_path = r"C:\Users\ChromeDriver\chromedriver.exe"
# service = Service(executable_path=chromes_driver_path)
# driver = webdriver.Chrome(service=service)

stadt_page = "https://awido.cubefour.de/Customer/regensburg/mobile/#load"
gemeinde_page = "https://www.entsorgungsdaten.de/landkreiskalender/"
month = datetime.now().month + 2


<<<<<<< HEAD
def get_disposal_data(stadt):
=======
def get_disposal_data(stadt, gemeinde):
>>>>>>> 41675da (Adjusted function calls and date formats)
    try:
        driver.get(url=stadt_page)
    except ConnectionError:
        print("No Connection")

    print(f"Getting Stadt Data...")
    delay = 30
    solution_list = []
    disposal_dict = {}

    for name in stadt:
<<<<<<< HEAD
        WebDriverWait(driver, delay).until(
            lambda x: x.find_element(by=By.XPATH, value="/html/body/div[15]/div[2]/div[3]/div[2]/div"))
=======
        disposal_dict.clear()
        driver.find_element(by=By.XPATH, value=f"//a[contains(text(), '{name}')]").click()
        streetname = driver.find_element(by=By.XPATH, value="//*[@id='contain']/div[2]/h1")
        streetname = [streetname.text.split("-")[1].split(" ")[1]]
        print(f"streetname: {streetname} \n ")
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
>>>>>>> 41675da (Adjusted function calls and date formats)
        try:
            driver.find_element(by=By.XPATH, value="/html/body/div[15]/div[2]/div[3]/div[2]/div").click()
        except selenium.common.exceptions.ElementClickInterceptedException:
            print("First click did not work. Refreshing...")
            driver.refresh()
            WebDriverWait(driver, delay).until(
                lambda x: x.find_element(by=By.XPATH, value="/html/body/div[15]/div[2]/div[3]/div[2]/div"))
            driver.find_element(by=By.XPATH, value="/html/body/div[15]/div[2]/div[3]/div[2]/div").click()

        input_street = driver.find_element(by=By.XPATH, value="/html/body/div[15]/div[2]/div[3]/div[2]/div/div/select")
        time.sleep(2)
        input_street.send_keys(name)
        input_street.send_keys(Keys.ENTER)

        WebDriverWait(driver, delay).until(
            lambda x: x.find_element(by=By.XPATH, value="/html/body/div[15]/div[3]/a/span"))
        driver.find_element(by=By.XPATH, value="/html/body/div[15]/div[3]/a/span").click()
        time.sleep(4)

        # Calendar select
        WebDriverWait(driver, delay).until(
            lambda x: x.find_element(by=By.XPATH, value="/html/body/div[1]/div[4]/div/ul/li[2]/a/span"))
        driver.find_element(by=By.XPATH, value="/html/body/div[1]/div[4]/div/ul/li[2]/a/span").click()
        time.sleep(3)

        # Alle Termine select
        WebDriverWait(driver, delay).until(
            lambda x: x.find_element(by=By.XPATH, value="/html/body/div[16]/div[1]/div/ul/li[3]/a/span"))
        driver.find_element(by=By.XPATH, value="/html/body/div[16]/div[1]/div/ul/li[3]/a/span").click()

        disposal_dict.clear()
        transaction = True
        counter = 1

        # Datum, Container select
        while transaction is True:
            try:
                date = driver.find_element(by=By.XPATH, value=f"/html/body/div[16]/div[2]/table/tbody/tr[{counter}]/td["
                                                              f"2]/span[1]")
                counter += 1
                month_selected = int(date.text.split(".")[1])
                if month < month_selected:
                    transaction = False
            except NoSuchElementException:
                transaction = False

        streetname = driver.find_element(by=By.XPATH, value=f"/html/body/div[16]/div[2]/table/tbody/tr[1]/td["
                                                            f"2]/span[3]").text
        streetname = streetname.split(",")[1].strip()
        print(f"Streetname: {streetname} \n")

        for i in range(1, counter - 1):
            date = driver.find_element(by=By.XPATH, value=f"/html/body/div[16]/div[2]/table/tbody/tr[{i}]/td["
                                                          f"2]/span[1]").text
            date = date.split(",")[1]
            garbage_bin = driver.find_element(by=By.XPATH, value=f"/html/body/div[16]/div[2]/table/tbody/tr[{i}]/td["
                                                                 f"2]/span[2]").text
            if garbage_bin in disposal_dict.keys():
                disposal_dict[garbage_bin].append(date)
            else:
                disposal_dict[garbage_bin] = [date]

        print("Adding data to disposal dict.")
        disposal_dict_deepcopy = copy.deepcopy(disposal_dict)
        disposal_dict_deepcopy = disposal_dict_deepcopy.fromkeys([streetname], disposal_dict_deepcopy)
        solution_list.append(disposal_dict_deepcopy)
        print("Data added to solution list.")

        WebDriverWait(driver, delay).until(
            lambda x: x.find_element(by=By.XPATH, value="/html/body/div[16]/div[3]/div/ul/li[1]/a/span"))
        driver.find_element(by=By.XPATH, value="/html/body/div[16]/div[3]/div/ul/li[1]/a/span").click()

        WebDriverWait(driver, delay).until(
            lambda x: x.find_element(by=By.XPATH, value="/html/body/div[1]/div[1]/table/tbody/tr/td[3]/div/button"))
        driver.find_element(by=By.XPATH, value="/html/body/div[1]/div[1]/table/tbody/tr/td[3]/div/button").click()
    return solution_list
