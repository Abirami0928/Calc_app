import requests

data_to_be_sent = {
    "num1": 60,
    "num2": 30,
    "op": 'div'
}

url = "http://127.0.0.1:5000/trial"

response = requests.post(url, data=data_to_be_sent)

if response.status_code == 200:
    print("Success")
    print(response.text)
else:
    print("Error")