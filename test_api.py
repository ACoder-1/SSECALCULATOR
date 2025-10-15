import requests
import json

# Get the base URL
BASE_URL = "http://127.0.0.1:1704"  # Replace with your actual URL

def test_health():
    """Test health endpoint"""
    url = f"{BASE_URL}/api/health"
    response = requests.get(url)
    
    print("=" * 50)
    print("TEST: Health Check")
    print(f"URL: {url}")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print("=" * 50)
    print()

def test_addition(num1, num2):
    """Test addition endpoint"""
    url = f"{BASE_URL}/api/calculate/add"
    payload = {"num1": num1, "num2": num2}
    headers = {"Content-Type": "application/json"}
    
    response = requests.post(url, json=payload, headers=headers)
    
    print("=" * 50)
    print("TEST: Addition")
    print(f"URL: {url}")
    print(f"Payload: {payload}")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print("=" * 50)
    print()

def test_subtraction(num1, num2):
    """Test subtraction endpoint"""
    url = f"{BASE_URL}/api/calculate/subtract"
    payload = {"num1": num1, "num2": num2}
    headers = {"Content-Type": "application/json"}
    
    response = requests.post(url, json=payload, headers=headers)
    
    print("=" * 50)
    print("TEST: Subtraction")
    print(f"URL: {url}")
    print(f"Payload: {payload}")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print("=" * 50)
    print()

def test_multiplication(num1, num2):
    """Test multiplication endpoint"""
    url = f"{BASE_URL}/api/calculate/multiply"
    payload = {"num1": num1, "num2": num2}
    headers = {"Content-Type": "application/json"}
    
    response = requests.post(url, json=payload, headers=headers)
    
    print("=" * 50)
    print("TEST: Multiplication")
    print(f"URL: {url}")
    print(f"Payload: {payload}")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print("=" * 50)
    print()

def test_division(num1, num2):
    """Test division endpoint"""
    url = f"{BASE_URL}/api/calculate/divide"
    payload = {"num1": num1, "num2": num2}
    headers = {"Content-Type": "application/json"}
    
    response = requests.post(url, json=payload, headers=headers)
    
    print("=" * 50)
    print("TEST: Division")
    print(f"URL: {url}")
    print(f"Payload: {payload}")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print("=" * 50)
    print()

def test_division_by_zero():
    """Test division by zero error handling"""
    url = f"{BASE_URL}/api/calculate/divide"
    payload = {"num1": 10, "num2": 0}
    headers = {"Content-Type": "application/json"}
    
    response = requests.post(url, json=payload, headers=headers)
    
    print("=" * 50)
    print("TEST: Division by Zero (Error Handling)")
    print(f"URL: {url}")
    print(f"Payload: {payload}")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print("=" * 50)
    print()

def test_invalid_input():
    """Test invalid input error handling"""
    url = f"{BASE_URL}/api/calculate/add"
    payload = {"num1": "abc", "num2": 5}
    headers = {"Content-Type": "application/json"}
    
    response = requests.post(url, json=payload, headers=headers)
    
    print("=" * 50)
    print("TEST: Invalid Input (Error Handling)")
    print(f"URL: {url}")
    print(f"Payload: {payload}")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print("=" * 50)
    print()

if __name__ == "__main__":
    print("\n" + "="*50)
    print("CALCULATOR API - COMPREHENSIVE TEST SUITE")
    print("="*50 + "\n")
    
    # Run all tests
    test_health()
    test_addition(10, 5)
    test_subtraction(20, 8)
    test_multiplication(7, 6)
    test_division(100, 4)
    test_division_by_zero()
    test_invalid_input()
    
    print("\n" + "="*50)
    print("ALL TESTS COMPLETED")
    print("="*50 + "\n")