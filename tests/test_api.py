"""
API test suite
"""
import requests
import json
from typing import Optional

BASE_URL = "http://localhost:8000"


class APITester:
    """Test client for the API"""
    
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
    
    def test_health(self) -> bool:
        """Test health endpoint"""
        print("Testing /health endpoint...")
        try:
            response = requests.get(f"{self.base_url}/health")
            print(f"Status: {response.status_code}")
            print(f"Response: {json.dumps(response.json(), indent=2)}")
            print()
            return response.status_code == 200
        except Exception as e:
            print(f"Error: {str(e)}\n")
            return False
    
    def test_root(self) -> bool:
        """Test root endpoint"""
        print("Testing / endpoint...")
        try:
            response = requests.get(f"{self.base_url}/")
            print(f"Status: {response.status_code}")
            print(f"Response: {json.dumps(response.json(), indent=2)}")
            print()
            return response.status_code == 200
        except Exception as e:
            print(f"Error: {str(e)}\n")
            return False
    
    def test_diseases(self) -> bool:
        """Test diseases endpoint"""
        print("Testing /diseases endpoint...")
        try:
            response = requests.get(f"{self.base_url}/diseases")
            print(f"Status: {response.status_code}")
            print(f"Response: {json.dumps(response.json(), indent=2)}")
            print()
            return response.status_code == 200
        except Exception as e:
            print(f"Error: {str(e)}\n")
            return False
    
    def test_detect(self, image_path: str) -> bool:
        """Test disease detection endpoint"""
        print(f"Testing /detect endpoint with image: {image_path}...")
        try:
            with open(image_path, 'rb') as f:
                files = {'file': (image_path, f, 'image/jpeg')}
                response = requests.post(f"{self.base_url}/detect", files=files)
                print(f"Status: {response.status_code}")
                print(f"Response: {json.dumps(response.json(), indent=2)}")
                print()
                return response.status_code == 200
        except FileNotFoundError:
            print(f"Image file not found: {image_path}\n")
            return False
        except Exception as e:
            print(f"Error: {str(e)}\n")
            return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("Wheat Disease Detection API - Test Suite")
    print("=" * 60)
    print()
    
    tester = APITester()
    
    results = {
        "health": tester.test_health(),
        "root": tester.test_root(),
        "diseases": tester.test_diseases(),
    }
    
    # Test detection (uncomment when you have an image)
    # results["detect"] = tester.test_detect("path/to/your/test/image.jpg")
    
    print("=" * 60)
    print("Test Results Summary")
    print("=" * 60)
    for test_name, passed in results.items():
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{test_name.upper()}: {status}")
    print("=" * 60)
    
    if all(results.values()):
        print("\nAll tests passed! ✓")
    else:
        print("\nSome tests failed. Please check the output above.")


if __name__ == "__main__":
    main()

