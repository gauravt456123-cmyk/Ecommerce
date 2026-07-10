import requests
from .models import MetalPrice
from datetime import timedelta
from django.utils import timezone



def get_price():
    
    price = MetalPrice.objects.first()

    if price is None or timezone.now() - price.updated_at > timedelta(hours=24):
        try:
            print("Getting price from API")
            gold = fetch_price("XAU")
            silver = fetch_price("XAG")

            if not price:
                price = MetalPrice.objects.create(gold_price = gold["price_gram_24k"],silver_price =  silver["price_gram_24k"])
            
            else:
                price.gold_price = gold["price_gram_24k"]
                price.silver_price = silver["price_gram_24k"]
                price.save()
        
        except Exception as e:
            print("Unexpected error:", e)
    

    print("Getting price from db")
    return {"Gold_price":price.gold_price,"Silver_price":price.silver_price}

def fetch_price(sym):
    api_key = "goldapi-a161170c84939ce75561ca6c7696a348-io"
    symbol = sym
    curr = "INR"
    date = ""

    url = f"https://www.goldapi.io/api/{symbol}/{curr}{date}"
    
    headers = {
        "x-access-token": api_key,
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()

        result = response.json()
        return result
    except requests.exceptions.RequestException as e:
        print("Error:", str(e))



