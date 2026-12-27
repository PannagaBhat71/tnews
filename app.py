import requests
import os
import sys
from dotenv import load_dotenv

base_url = "https://newsdata.io/api/2/news"
load_dotenv()
API_KEY = os.getenv("NEWSDATA_API_KEY")

def get_news(query,category):

        params = {
            "apikey": API_KEY,
            "q_in_title": query,
            "country": "in",
            "language": "en",
            "category": category,
            "from_date": "2026-11-27",
            "to_date": "2026-12-27",
        }
        response = requests.get(base_url,params=params,timeout=10)

        if response.status_code!=200:
              sys.exit("not able to retrieve data pls try again")
            
        else:
            data = response.json()
            return data

print("============Breaking News============")

while True:
    print("1.Check news")
    print("2.Exit")
    choice = int(input("enter ur choice:"))

    if(choice==1):
        query = input("Enter the news u want to search for:")
        print("categories to choose breaking,business,crime,domestic,education,entertainment,environment,food,health,politics")
        category = input("Enter which category:")
        newsdata = get_news(query,category)
        latestnews = newsdata["results"][0]

        print(f"HEADLINE:{latestnews["title"]}")
        print(" ")
        print(f"DESCRIPTION:{latestnews["meta_description"]}")
        print(" ")
    elif(choice==2):
         break
    else:
         print("Enter choice 1 and 2")
