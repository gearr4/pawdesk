import requests

reply = requests.get("http://localhost:8000/dogs.html")
print(reply.status_code)
print(reply.text)
if reply.status_code == 200:
    print("page found")
else:
    print(f"something went wrong. status code is {reply.status_code}")
