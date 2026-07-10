import requests

def enquiry(card_no,pin):

    url = "http://cards.vdwebapi.com/vdapi/getBalance/"
    access_key = "ahqyAVRUocSZ9tWtode0i9LSogCb"
    store_key = "VDJ1"


    body = {
            "accessKey": access_key,
            "store_key": store_key,
            "cardNo": str(card_no),
            "PIN": str(pin)
            }
    
    res = {}

    try:
        print(body)
        response = requests.post(url,json=body)
        data = response.json()[0]

        if data["resultCode"] == "0":
            print("result code == 0")
            res['valid'] = True
            res['discount'] = data['balanceTotal']
            res['message'] = data['getMarketingMessage']            
        else:
            print("result code == -1")
            print(data)
            res['valid'] = False
            res['discount'] = 0
            res['message'] = data['getMarketingMessage']
    
    except:
        print("fahhhhh")
        res['valid'] = False
        res['discount'] = 0
        res['message'] = 'Unable to process gift card right now'

    return res

def redeem(card_no):
    return True