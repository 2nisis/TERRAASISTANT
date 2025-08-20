#!/usr/bin/env python3
"""
Focused test for Workeen AI PDF Content Integration
Tests the 21 specific questions from the review request
"""

import requests
import json
import time

def test_workeen_pdf_content():
    """Test the 21 specific Workeen PDF questions"""
    
    # Use local backend URL to avoid external timeout issues
    api_url = "http://localhost:8001/api"
    
    # The 21 specific questions from the review request
    test_questions = [
        # SIGN-IN & FIRST STEPS (Q1-Q4)
        ("Q1", "Where do I sign in to Workeen?", "https://app.workeen.ai"),
        ("Q2", "What do I do on first login to Workeen?", "provided password + change via Company → Users"),
        ("Q3", "How do I reset a forgotten password in Workeen?", "Forgot your password? Click here"),
        ("Q4", "How do I set the time zone in Workeen?", "User Profile → Settings → Time Zone"),
        
        # ACCOUNT & COMPANY STRUCTURE (Q5-Q8)
        ("Q5", "Where do I enter company details in Workeen?", "Company → Company"),
        ("Q6", "Why must I create at least one department in Workeen?", "Main/Central department limitations"),
        ("Q7", "What department settings matter for scheduling in Workeen?", "Template Duration"),
        ("Q8", "Can I move a department in Workeen?", "restrictions"),
        
        # USERS & ROLES (Q9-Q12)
        ("Q9", "What user roles exist in Workeen?", "Global Admin, Division Admin, Manager"),
        ("Q10", "What can a Global Admin do in Workeen?", "global data management, billing"),
        ("Q11", "Can Division Admins create other admins in Workeen?", "within department permissions"),
        ("Q12", "What's the password complexity rule in Workeen?", "8-20 chars with requirements"),
        
        # SKILLS & EMPLOYMENT (Q13-Q16)
        ("Q13", "Are categories/skills mandatory in Workeen?", "optional but helpful"),
        ("Q14", "How are skills modeled in Workeen?", "Skill Types, levels 1-5"),
        ("Q15", "What's the difference between Mandatory vs Desired skills in Workeen?", "assignment rules"),
        ("Q16", "What are Employment Rules for in Workeen?", "labor-law compliance"),
        
        # EMPLOYEES & GROUPS (Q17-Q19)
        ("Q17", "Where can I add employees in Workeen?", "Employees page, lowest-level departments"),
        ("Q18", "What fields can I set for an employee in Workeen?", "details, contacts, category"),
        ("Q19", "What types of Employee Groups exist in Workeen?", "Collaboration types"),
        
        # CLIENTS, LOCATIONS, SPOTS (Q20-Q21)
        ("Q20", "What are Spots in Workeen?", "specific places, Spot Skills"),
        ("Q21", "Can I delete a Spot or Location in Workeen?", "linking restrictions")
    ]
    
    print("🧪 WORKEEN AI PDF CONTENT INTEGRATION TEST")
    print("=" * 70)
    print(f"Testing {len(test_questions)} specific questions from the review request")
    print("=" * 70)
    
    passed = 0
    failed = 0
    
    for q_num, question, expected_content in test_questions:
        print(f"\n📋 {q_num}: {question}")
        
        try:
            # Test the query
            payload = {"query": question, "max_results": 5}
            response = requests.post(f"{api_url}/query", json=payload, timeout=45)
            
            if response.status_code == 200:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Check if the expected content is present (case-insensitive)
                expected_lower = expected_content.lower()
                
                # For complex expected content, check for key terms
                if "→" in expected_content:
                    # Menu navigation pattern
                    parts = [part.strip().lower() for part in expected_content.split("→")]
                    content_found = all(part in answer for part in parts)
                elif "," in expected_content and len(expected_content.split(",")) > 2:
                    # Multiple items pattern
                    items = [item.strip().lower() for item in expected_content.split(",")]
                    content_found = sum(1 for item in items if item in answer) >= len(items) // 2
                else:
                    # Simple content check
                    key_terms = expected_lower.split()
                    content_found = sum(1 for term in key_terms if term in answer) >= len(key_terms) // 2
                
                if content_found:
                    print(f"✅ PASSED - Found expected content")
                    print(f"   Response: {answer[:150]}...")
                    passed += 1
                else:
                    print(f"❌ FAILED - Expected content not found")
                    print(f"   Expected: {expected_content}")
                    print(f"   Response: {answer[:150]}...")
                    failed += 1
            else:
                print(f"❌ FAILED - HTTP {response.status_code}")
                failed += 1
                
        except Exception as e:
            print(f"❌ FAILED - Error: {str(e)}")
            failed += 1
        
        # Small delay between requests
        time.sleep(1)
    
    # Summary
    print("\n" + "=" * 70)
    print("📊 WORKEEN PDF CONTENT TEST RESULTS")
    print("=" * 70)
    print(f"Total Questions: {len(test_questions)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Success Rate: {(passed/len(test_questions)*100):.1f}%")
    
    if passed == len(test_questions):
        print("🎉 ALL WORKEEN PDF CONTENT TESTS PASSED!")
        return True
    else:
        print(f"⚠️  {failed} test(s) failed. Workeen PDF content may need verification.")
        return False

if __name__ == "__main__":
    success = test_workeen_pdf_content()
    exit(0 if success else 1)