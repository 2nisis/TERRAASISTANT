#!/usr/bin/env python3
"""
Focused Backend Testing for High Priority Failing Test Cases
Tests the specific queries mentioned in the review request
"""

import requests
import json
import time

class FocusedTester:
    def __init__(self, base_url="https://smart-terracom.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.tests_run = 0
        self.tests_passed = 0
        
    def log_test(self, name: str, success: bool, details: str = ""):
        """Log test results"""
        self.tests_run += 1
        if success:
            self.tests_passed += 1
            print(f"✅ {name}: PASSED {details}")
        else:
            print(f"❌ {name}: FAILED {details}")
        return success

    def test_query(self, test_name: str, query: str, expected_elements: list, check_function=None):
        """Generic test function for RAG queries"""
        try:
            payload = {"query": query, "max_results": 5}
            
            print(f"🎯 Testing {test_name}: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            
            if response.status_code != 200:
                return self.log_test(test_name, False, f"- Status: {response.status_code}")
            
            data = response.json()
            answer = data.get('answer', '')
            
            if check_function:
                success, details = check_function(answer)
                return self.log_test(test_name, success, details)
            else:
                # Default check: look for expected elements
                answer_lower = answer.lower()
                found_elements = [e for e in expected_elements if e.lower() in answer_lower]
                success = len(found_elements) >= len(expected_elements) * 0.75  # At least 75% match
                
                details = f"- Found: {found_elements} ({len(found_elements)}/{len(expected_elements)})"
                return self.log_test(test_name, success, details)
                
        except Exception as e:
            return self.log_test(test_name, False, f"- Error: {str(e)}")

    def check_checkpoint_types(self, answer):
        """Check QRPatrol checkpoint types"""
        answer_lower = answer.lower()
        expected_types = ['qr codes', 'nfc tags', 'beacons', 'virtual checkpoints']
        found_types = [t for t in expected_types if t in answer_lower]
        
        success = len(found_types) == 4
        details = f"- Found types: {found_types} ({len(found_types)}/4)"
        return success, details

    def check_pricing_queries(self, answer):
        """Check QRPatrol pricing"""
        expected_prices = ['2.46', '4.91', '9.25']
        plan_types = ['base', 'pro', 'gold']
        
        found_prices = [p for p in expected_prices if p in answer]
        found_plans = [p for p in plan_types if p.lower() in answer.lower()]
        
        success = len(found_prices) >= 2 and len(found_plans) >= 2
        details = f"- Prices: {found_prices}, Plans: {found_plans}"
        return success, details

    def check_annual_discounts(self, answer):
        """Check QRPatrol annual discounts"""
        has_15_percent = '15%' in answer
        has_20_percent = '20%' in answer
        has_base_pro = 'base' in answer.lower() and 'pro' in answer.lower()
        has_gold = 'gold' in answer.lower()
        
        success = has_15_percent and has_20_percent and has_base_pro and has_gold
        details = f"- 15%: {has_15_percent}, 20%: {has_20_percent}, Base/Pro: {has_base_pro}, Gold: {has_gold}"
        return success, details

    def check_patrol_actions(self, answer):
        """Check guard patrol actions"""
        answer_lower = answer.lower()
        expected_actions = ['start patrol', 'scan checkpoint', 'incident', 'sos', 'end patrol']
        found_actions = [a for a in expected_actions if a in answer_lower]
        
        success = len(found_actions) >= 2
        details = f"- Found actions: {found_actions} ({len(found_actions)}/5 possible)"
        return success, details

    def check_user_guides(self, answer):
        """Check QRPatrol user guides"""
        answer_lower = answer.lower()
        has_learning_center = 'learning.qrpatrol.com' in answer_lower
        has_pdf_mention = 'pdf' in answer_lower
        
        success = has_learning_center and has_pdf_mention
        details = f"- Learning center: {has_learning_center}, PDF mention: {has_pdf_mention}"
        return success, details

    def check_workeen_pricing(self, answer):
        """Check Workeen AI pricing"""
        has_price_2 = '$2' in answer
        has_per_employee = 'per employee' in answer.lower()
        has_per_month = 'per month' in answer.lower()
        
        success = has_price_2 and has_per_employee and has_per_month
        details = f"- $2: {has_price_2}, per employee: {has_per_employee}, per month: {has_per_month}"
        return success, details

    def check_face_verification(self, answer):
        """Check face verification training"""
        answer_lower = answer.lower()
        has_4_photos = '4 photos' in answer_lower or 'up to 4' in answer_lower
        has_face_verification = 'face verification' in answer_lower
        
        success = has_4_photos and has_face_verification
        details = f"- 4 photos: {has_4_photos}, Face verification: {has_face_verification}"
        return success, details

    def check_azure_ad(self, answer):
        """Check Azure AD login"""
        answer_lower = answer.lower()
        has_azure_support = 'azure' in answer_lower or 'entra' in answer_lower
        has_microsoft_signin = 'microsoft' in answer_lower and 'sign' in answer_lower
        has_enabled_mention = 'enabled' in answer_lower or 'administrator' in answer_lower
        
        success = has_azure_support and (has_microsoft_signin or has_enabled_mention)
        details = f"- Azure/Entra: {has_azure_support}, Microsoft sign-in: {has_microsoft_signin}, Enabled: {has_enabled_mention}"
        return success, details

    def run_focused_tests(self):
        """Run focused tests on high priority failing test cases"""
        print("🎯 Starting Focused Backend Testing for High Priority Test Cases")
        print("=" * 70)
        
        start_time = time.time()
        
        # Test 1: QRPatrol Checkpoint Types
        self.test_query(
            "QRPatrol Checkpoint Types",
            "Which checkpoint types does QR-Patrol support?",
            [],
            self.check_checkpoint_types
        )
        
        # Test 2: QRPatrol Pricing Queries
        self.test_query(
            "QRPatrol Pricing Queries",
            "QR-Patrol pricing: Starting from per guard/month",
            [],
            self.check_pricing_queries
        )
        
        # Test 3: QRPatrol Annual Discounts
        self.test_query(
            "QRPatrol Annual Discounts",
            "QR-Patrol pricelist: annual discount percentages by tier",
            [],
            self.check_annual_discounts
        )
        
        # Test 4: Guard Patrol Actions
        self.test_query(
            "Guard Patrol Actions",
            "Give two actions from Perform a patrol as a Guard (mobile)",
            [],
            self.check_patrol_actions
        )
        
        # Test 5: QRPatrol User Guides
        self.test_query(
            "QRPatrol User Guides",
            "Where do I find QR-Patrol User Guides?",
            [],
            self.check_user_guides
        )
        
        # Test 6: Workeen AI Pricing
        self.test_query(
            "Workeen AI Pricing",
            "Workeen AI pricing per employee per month",
            [],
            self.check_workeen_pricing
        )
        
        # Test 7: Face Verification Training
        self.test_query(
            "Face Verification Training",
            "Face Verification training: how many photos per guard?",
            [],
            self.check_face_verification
        )
        
        # Test 8: Azure AD Login
        self.test_query(
            "Azure AD Login",
            "Azure AD/Entra login option for QR-Patrol web app?",
            [],
            self.check_azure_ad
        )
        
        # Additional pattern variations
        print("\n🔄 Testing Pattern Variations...")
        
        # Test QR-Patrol variations
        variations = ["qr-patrol", "qr patrol", "qrpatrol"]
        for variation in variations:
            self.test_query(
                f"Pattern: {variation}",
                f"What is {variation}?",
                ["security", "patrol", "guard"]
            )
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Results summary
        print("\n" + "=" * 70)
        print("📋 FOCUSED TEST RESULTS SUMMARY")
        print("=" * 70)
        print(f"Tests Run: {self.tests_run}")
        print(f"Tests Passed: {self.tests_passed}")
        print(f"Tests Failed: {self.tests_run - self.tests_passed}")
        print(f"Success Rate: {(self.tests_passed/self.tests_run)*100:.1f}%")
        print(f"Duration: {duration:.1f} seconds")
        
        if self.tests_passed == self.tests_run:
            print("🎉 ALL HIGH PRIORITY TESTS PASSED!")
            return True
        else:
            failed = self.tests_run - self.tests_passed
            print(f"⚠️  {failed} HIGH PRIORITY TEST(S) FAILED.")
            return False

def main():
    """Main test execution"""
    print("High Priority Failing Test Cases - Backend Testing")
    print("Testing against: https://smart-terracom.preview.emergentagent.com")
    
    tester = FocusedTester()
    success = tester.run_focused_tests()
    
    return 0 if success else 1

if __name__ == "__main__":
    exit(main())