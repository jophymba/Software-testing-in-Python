import unittest
from unittest import TestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep


class TestWeb(TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get("http://localhost:3000/index.html")

    def testovani_webu(self):
        sleep(2)
        ukol = self.driver.find_element(By.ID, "ukol")
        ukol.clear()
        ukol.send_keys("Naučit se Selenium")
        tlacitko = self.driver.find_element(By.ID, "submit")
        tlacitko.click()
        sleep(2)
        ukoly = self.driver.find_elements(By.TAG_NAME, "li")
        self.assertTrue(len(ukoly) > 0)
        self.assertEqual("Naučit se Selenium", ukoly[0].text)
        sleep(2)

    def tearDown(self):
        self.driver.quit()

if __name__ == '__main__':
    unittest.main()
