#!/usr/bin/env python3
"""
Focused test for QR-Patrol pattern variations support
"""

import requests
import sys
import json

def test_qrpatrol_pattern_variations():
    """Test various QR-Patrol pattern variations"""
    base_url = "https://smart-terracom.preview.emergentagent.com"
    api_url = f"{base_url}/api"
    
    patterns = ["qr-patrol", "qr patrol", "qrpatrol"]
    results = []
    
    for pattern in patterns:
        try:
            query = f"What is {pattern}?"
            payload = {"query": query, "max_results": 3}
            
            print(f"🔄 Testing pattern variation: '{pattern}'")
            response = requests.post(f"{api_url}/query", json=payload, timeout=20)
            
            if response.status_code == 200:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Should recognize all variations and provide QR-Patrol info
                mentions_qrpatrol = any(p in answer for p in ['qrpatrol', 'qr patrol', 'qr-patrol'])
                mentions_security = 'security' in answer or 'patrol' in answer or 'guard' in answer
                
                pattern_success = mentions_qrpatrol and mentions_security
                results.append({
                    'pattern': pattern,
                    'success': pattern_success,
                    'mentions_qrpatrol': mentions_qrpatrol,
                    'mentions_security': mentions_security,
                    'answer_snippet': answer[:200] + '...' if len(answer) > 200 else answer
                })
                
                status = "✅ PASSED" if pattern_success else "❌ FAILED"
                print(f"   {status} - QRPatrol: {mentions_qrpatrol}, Security: {mentions_security}")
                
            else:
                results.append({
                    'pattern': pattern,
                    'success': False,
                    'error': f"HTTP {response.status_code}"
                })
                print(f"   ❌ FAILED - HTTP {response.status_code}")
                
        except Exception as e:
            results.append({
                'pattern': pattern,
                'success': False,
                'error': str(e)
            })
            print(f"   ❌ FAILED - Error: {str(e)}")
    
    # Overall assessment
    successful_patterns = [r for r in results if r.get('success', False)]
    success_rate = len(successful_patterns) / len(patterns) * 100
    
    print(f"\n📊 Pattern Variations Test Results:")
    print(f"   Successful patterns: {len(successful_patterns)}/{len(patterns)}")
    print(f"   Success rate: {success_rate:.1f}%")
    
    # Detailed results
    print(f"\n📋 Detailed Results:")
    for result in results:
        print(f"   Pattern '{result['pattern']}': {'✅' if result.get('success') else '❌'}")
        if 'answer_snippet' in result:
            print(f"      Answer: {result['answer_snippet']}")
        if 'error' in result:
            print(f"      Error: {result['error']}")
    
    return success_rate >= 66.7  # At least 2/3 patterns should work

if __name__ == "__main__":
    success = test_qrpatrol_pattern_variations()
    if success:
        print("\n🎉 QR-Patrol pattern variations test PASSED!")
        sys.exit(0)
    else:
        print("\n⚠️  QR-Patrol pattern variations test FAILED!")
        sys.exit(1)