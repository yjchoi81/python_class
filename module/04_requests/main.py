import requests
from urllib.parse import quote

country = input("나라이름을 입력하세요: ")

APIURL = "https://restcountries.com/v3.1/name/"
response = requests.get(APIURL + quote(country))

# JSON 데이터 가져오기
info = response.json()[0]  # 리스트 안 첫 번째 나라

# 나라 이름
name = info["name"]["common"]

# 화폐 이름 (여러 개일 수 있음)
currencies = ", ".join([curr["name"] for curr in info["currencies"].values()])

# 인구수
population = info["population"]

# 출력
print (info)
print(f"Country name: {name}")
print(f"Country currency: {currencies}")
print(f"Country population: {population}")


