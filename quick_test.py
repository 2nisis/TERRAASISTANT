#!/usr/bin/env python3
"""
Quick test for pattern variations with shorter timeout
"""

import requests
import json

def quick_test():
    base_url = "https://smart-terracom.preview.emergentagent.com"
    api_url = f"{base_url}/api"
    
    # Test one simple query with short timeout
    try:
        query = "qrpatrol checkpoint types"
        payload = {"query": query, "max_results": 3}
        
        print(f"Testing: {query}")
        response = requests.post(f"{api_url}/query", json=payload, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            answer = data.get('answer', '')
            print(f"✅ SUCCESS: {answer[:200]}...")
            return True
        else:
            print(f"❌ HTTP {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

if __name__ == "__main__":
    quick_test()