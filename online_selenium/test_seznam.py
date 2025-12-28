import unittest
from unittest import TestCase
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from time import sleep


class TestSeznamu(TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get("https://www.seznam.cz")

    def testovani_seznamu(self):

        self.driver.maximize_window()
        vstup = self.driver.find_element(By.XPATH, '//*[@id="main-content"]/div[1]/div[2]/div/div/div[1]/header/div/div/div/div[1]/div/form/div/label/input')
        sleep(2)
        vstup.clear()
        vstup.send_keys("python")
        sleep(2)
        vstup.send_keys(Keys.ENTER)
        input()
        self.driver.quit()    

if __name__ == '__main__':
    unittest.main()