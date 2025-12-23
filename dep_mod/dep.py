import requests

def dep():
    response = requests.get("https://httpbin.org/get")
    print("Status:", response.status_code)
    print("Body:", response.text)

if __name__ == "__main__":
    dep()
