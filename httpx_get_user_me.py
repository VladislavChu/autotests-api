import httpx

user_data = {
    "email": "vladik@test.com",
    "password": "test123"
}

response1 = httpx.post("http://localhost:8000/api/v1/authentication/login", json=user_data)

print(response1.status_code)
print(response1.json())

data = response1.json()
access_token = data["token"]["accessToken"]

headers = {
    "Authorization": f"Bearer {access_token}"
}

response2 = httpx.get("http://localhost:8000/api/v1/users/me", headers=headers)

print(response2.status_code)
print(response2.json())