import requests

amount=""
while not(amount.isdigit()):
    amount=input("Enter the amount of US Dollars to convert:")

url="https://api.frankfurter.dev/v1/latest?amount="+amount
url=url+"&to=JPY&from=USD"
#print(url)
req=requests.get(url)   # make the web (API) request
data=req.json()  # The json method returns a Python dictionary
#print(data)   # prints the entire dictionary
print("Japanese Yen=",data["rates"]["JPY"])