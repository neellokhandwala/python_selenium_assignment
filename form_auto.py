from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

form_data = {
    "Full Name": "Neel Lokhandwala",
    "Contact Number": "6354656097",
    "Email ID": "nvlokhand@gmail.com",
    "Full Address": "Vellore Institute of Technology",
    "Pin Code": "632014",
    "Date of Birth": "03-02-2005",  # ISO format for date input
    "Gender": "Male",
    "Verification Code": "GNFPYC"
}

options = Options()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

driver.get("https://docs.google.com/forms/d/e/1FAIpQLSdUCd3UWQ3VOgeg0ZzNeT-xzNawU8AJ7Xidml-w1vhfBcvBWQ/viewform")
time.sleep(3)

questions = driver.find_elements(By.XPATH, '//div[@role="listitem"]')

for q in questions:
    text = q.text.lower()
    try:
        if "full name" in text and "address" not in text:
            el = q.find_element(By.XPATH, './/input')
            el.clear()
            el.send_keys(form_data["Full Name"])

        elif "contact" in text or "write the 10 digits" in text:
            el = q.find_element(By.XPATH, './/input')
            el.clear()
            el.send_keys(form_data["Contact Number"])

        elif "email" in text:
            try:
                el = q.find_element(By.XPATH, './/input[@type="email"]')
            except:
                el = q.find_element(By.XPATH, './/input')
            el.clear()
            el.send_keys(form_data["Email ID"])

        elif "full address" in text or ("address" in text and "full" in text):
            el = q.find_element(By.XPATH, './/textarea | .//input')
            el.clear()
            el.send_keys(form_data["Full Address"])

        elif "pin" in text or "pin code" in text:
            el = q.find_element(By.XPATH, './/input')
            el.clear()
            el.send_keys(form_data["Pin Code"])

        elif "date of birth" in text or "date" in text:
            try:
                el = q.find_element(By.XPATH, './/input[@type="date"]')
                el.send_keys(form_data["Date of Birth"])
            except:
                el = q.find_element(By.XPATH, './/input')
                el.clear()
                el.send_keys("03/02/2005")

        elif "gender" in text:
            radios = q.find_elements(By.XPATH, './/div[@role="radio"]')
            for r in radios:
                if form_data["Gender"].lower() in r.text.lower():
                    r.click()
                    break

        elif "type this code" in text or "verify" in text or "this code" in text:
            el = q.find_element(By.XPATH, './/input')
            el.clear()
            el.send_keys(form_data["Verification Code"])

    except Exception as e:
        print(f"Skipped one question due to error: {e}")
        continue

time.sleep(2)
try:
    submit = driver.find_element(By.XPATH, '//span[text()="Submit"]')
    submit.click()
except:
    try:
        submit = driver.find_element(By.XPATH, '//div[@role="button" and .//span[text()="Submit"]]')
        submit.click()
    except:
        print("Submit button not found.")

time.sleep(3)
driver.save_screenshot("form_confirmation.png")
input("✅ Form filled! Check browser and press Enter to close... ")
driver.quit()
