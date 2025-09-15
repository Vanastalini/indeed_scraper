from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import csv
from datetime import datetime

def scrape_indeed_jobs(keyword, location, pages=4):
    driver = webdriver.Chrome()  
    jobs = []

    for page in range(pages):
        url = f"https://www.indeed.com/jobs?q={keyword}&l={location}&start={page*10}"
        driver.get(url)
        time.sleep(3)

        job_cards = driver.find_elements(By.CLASS_NAME, "job_seen_beacon")

        for job in job_cards:
            try:
                title = job.find_element(By.CLASS_NAME, "jobTitle").text
            except:
                title = "Not Provided"

            
            try:
                date_posted = job.find_element(By.CLASS_NAME, "date").text
            except:
                date_posted = "Not Provided"

            job_url = job.find_element(By.TAG_NAME, "a").get_attribute("href")

            jobs.append({
                "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")  ,
                "Job Title": title  ,
                "Job URL": job_url
            })

    driver.quit()
    return jobs


def save_to_csv(jobs, filename="D:/python/indeed_jobs_output.csv"):
    fieldnames = ["Timestamp", "Job Title", "Job URL"]

    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(jobs)

    print(f"✅ Scraped {len(jobs)} jobs and saved to {filename}")


if __name__ == "__main__":
    keyword = input("Enter job keyword (e.g. python developer): ") or "python developer"
    location = input("Enter location (e.g. chennai): ") or "chennai"
    jobs = scrape_indeed_jobs(keyword, location, pages=4)
    save_to_csv(jobs)