import requests

url="https://api.frankfurter.dev/v1/latest"
req=requests.get(url)   # make the web (API) request
data=req.json()  # The json method returns a Python dictionary
print(data)   # prints the entire dictionary