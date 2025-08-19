#!/usr/bin/env python3
"""
Debug script to test vector retrieval functionality
"""

import requests
import json

def test_vector_retrieval():
    """Test the vector retrieval system"""
    
    # First, make sure we have scraped content
    print("1. Testing scraped content endpoint...")
    response = requests.get('http://localhost:8001/api/scraped-content')
    if response.status_code == 200:
        data = response.json()
        content_count = data.get('count', 0)
        print(f"✅ Found {content_count} scraped documents")
    else:
        print(f"❌ Failed to get scraped content: {response.status_code}")
        return
    
    # Test a simple query to see what sources are returned
    print("\n2. Testing simple query...")
    query_payload = {"query": "Workeen", "max_results": 5}
    response = requests.post('http://localhost:8001/api/query', json=query_payload)
    
    if response.status_code == 200:
        data = response.json()
        sources = data.get('sources', [])
        chunks = data.get('retrieved_chunks', [])
        answer = data.get('answer', '')
        
        print(f"Query: {data.get('query', 'N/A')}")
        print(f"Answer length: {len(answer)} characters")
        print(f"Sources returned: {len(sources)}")
        print(f"Chunks returned: {len(chunks)}")
        
        if sources:
            print("\nSource details:")
            for i, source in enumerate(sources):
                print(f"  Source {i+1}:")
                print(f"    Company: {source.get('company', 'N/A')}")
                print(f"    URL: {source.get('url', 'N/A')}")
                print(f"    Similarity: {source.get('similarity', 0):.4f}")
        else:
            print("❌ No sources returned!")
            
        if chunks:
            print(f"\nFirst chunk preview: {chunks[0][:200]}...")
        else:
            print("❌ No chunks returned!")
            
    else:
        print(f"❌ Query failed: {response.status_code}")
        print(response.text)

    # Test with a more specific query
    print("\n3. Testing specific query...")
    query_payload = {"query": "What services does Workeen.ai offer?", "max_results": 3}
    response = requests.post('http://localhost:8001/api/query', json=query_payload)
    
    if response.status_code == 200:
        data = response.json()
        sources = data.get('sources', [])
        print(f"Specific query sources: {len(sources)}")
        
        for i, source in enumerate(sources):
            print(f"  Source {i+1}: {source.get('company', 'N/A')} - Similarity: {source.get('similarity', 0):.4f}")
    else:
        print(f"❌ Specific query failed: {response.status_code}")

if __name__ == "__main__":
    test_vector_retrieval()