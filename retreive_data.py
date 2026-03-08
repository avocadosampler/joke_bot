import requests
import time
from pprint import pprint
import pandas as pd

url = 'https://v2.jokeapi.dev/joke/Any'

def get_joke_data(target_count=100):
    params = {
        "amount": 10,
        "safe-mode": True,
        "lang": "en",
    }
    all_jokes = []
    seen_ids = set()
    
    while len(all_jokes) < target_count:
        response = requests.get(url, params=params)
        data = response.json()
        if not data.get("error"):
            jokes = data.get("jokes", [])
            for joke in jokes:
                joke_id = joke.get('id')
                if joke_id not in seen_ids:
                    all_jokes.append(joke)
                    seen_ids.add(joke_id)
                    if len(all_jokes) >= target_count:
                        break
            print(f"Fetched {len(all_jokes)} unique jokes...")
        else:
            print(f"Error: {data.get('additionalInfo')}")
            break

        time.sleep(0.1)

    return all_jokes


def store_in_csv(jokes_list):
    rows = []
    for item in jokes_list:
        if item['type'] == 'single':
            item_dict = {'id': item['id'],'category': item['category'], 'joke': item['joke']}
        else:
            item_dict = {'id': item['id'],'category': item['category'], 'joke': f"{item['setup']}.....{item['delivery']}"}
        rows.append(item_dict)

    joke_db = pd.DataFrame(rows)

    joke_db.to_csv('jokes_db.csv')
    return 

if __name__ == '__main__':
    store_in_csv(get_joke_data())