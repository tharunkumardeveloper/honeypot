import requests
import json

BASE_URL = "http://localhost:5000"
API_KEY = "honeypot-secret-key-12345"

print("Testing Sample Honeypot API")
print("="*60)

# Test 1: Home endpoint
print("\n=== Test 1: Home Endpoint ===")
response = requests.get(f"{BASE_URL}/")
print(f"Status: {response.status_code}")
print(json.dumps(response.json(), indent=2))

# Test 2: Status endpoint
print("\n=== Test 2: Status Endpoint ===")
response = requests.get(f"{BASE_URL}/status")
print(f"Status: {response.status_code}")
print(json.dumps(response.json(), indent=2))

# Test 3: Interact without API key
print("\n=== Test 3: Interact Without API Key (Should Fail) ===")
response = requests.post(
    f"{BASE_URL}/interact",
    json={"test": "data"}
)
print(f"Status: {response.status_code}")
print(json.dumps(response.json(), indent=2))

# Test 4: Interact with wrong API key
print("\n=== Test 4: Interact With Wrong API Key (Should Fail) ===")
response = requests.post(
    f"{BASE_URL}/interact",
    headers={"x-api-key": "wrong-key"},
    json={"test": "data"}
)
print(f"Status: {response.status_code}")
print(json.dumps(response.json(), indent=2))

# Test 5: Interact with correct API key
print("\n=== Test 5: Interact With Correct API Key (Should Succeed) ===")
response = requests.post(
    f"{BASE_URL}/interact",
    headers={"x-api-key": API_KEY},
    json={"test": "validation", "message": "Hello honeypot!"}
)
print(f"Status: {response.status_code}")
print(json.dumps(response.json(), indent=2))

# Test 6: View logs
print("\n=== Test 6: View Logs ===")
response = requests.get(
    f"{BASE_URL}/logs",
    headers={"x-api-key": API_KEY}
)
print(f"Status: {response.status_code}")
print(json.dumps(response.json(), indent=2))

print("\n" + "="*60)
print("Testing complete!")
