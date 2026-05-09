import requests
import urllib3
from bs4 import BeautifulSoup
import csv

# Disable SSL warning
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url = "https://jobs.siemens-energy.com/en_US/jobs/Jobs/?29454=964495&29454_format=11381&29456=102117&29456_format=11383&listFilterMode=1&folderRecordsPerPage=20&"

headers = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:91.0) Gecko/20100101 Firefox/91.0"
}

response = requests.get(url, headers=headers, verify=False)
soup = BeautifulSoup(response.text, "lxml")

all_jobs=soup.find_all("h3",class_="article__header__text__title article__header__text__title--4")
csvfile=open('jobs.csv','w', newline='')
writer=csv.writer(csvfile)
writer.writerow(['Role','Link', 'Country', 'State', 'City', 'Full-time/Part-time', 'Experience Level'])  # Header row
for job in all_jobs:
    role=job.text.strip()
    link=job.find("a")["href"]
    details_response=requests.get(link,headers=headers, verify=False)
    details_soup=BeautifulSoup(details_response.text, "lxml")
    all_details=details_soup.find_all("div",class_="article__content__view__field__value")
    arr=[]
    for detail in all_details:
        arr.append(detail.text.strip())
    # Now assign after collecting all details
    if len(arr) > 8:
        country=arr[1]
        state=arr[2]
        city=arr[3]
        full_time_or_part_time=arr[7]
        experience_level=arr[8]
        writer.writerow([role, link, country, state, city, full_time_or_part_time, experience_level])
    else:
        # Handle case where not enough details
        writer.writerow([role, link, 'N/A', 'N/A', 'N/A', 'N/A', 'N/A'])
    
csvfile.close()



print(response.status_code)