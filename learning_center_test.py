#!/usr/bin/env python3
"""
QR-Patrol and Workeen Learning Center Comprehensive Test Suite
Tests the 14 specific questions from the review request after comprehensive scraping
"""

import requests
import sys
import json
import time
from datetime import datetime
from typing import Dict, Any, List

class LearningCenterTester:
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

    def query_api(self, query: str, max_results: int = 5) -> Dict[str, Any]:
        """Helper method to query the API"""
        payload = {"query": query, "max_results": max_results}
        response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"API returned status {response.status_code}")

    # QR-PATROL LEARNING CENTER TEST QUESTIONS (10 questions)
    
    def test_qr1_mobile_app_store(self) -> bool:
        """Q1: Is there mobile app on App Store?"""
        try:
            query = "Is there mobile app on App Store?"
            print(f"🎯 Testing QR-Patrol Q1: '{query}'")
            
            data = self.query_api(query)
            answer = data.get('answer', '').lower()
            
            # Should confirm QR-Patrol mobile apps on iOS App Store and Google Play Store
            has_app_store = 'app store' in answer
            has_google_play = 'google play' in answer or 'play store' in answer
            has_qr_patrol = any(term in answer for term in ['qr patrol', 'qrpatrol', 'qr-patrol'])
            
            overall_success = has_app_store and has_google_play and has_qr_patrol
            details = f"- App Store: {has_app_store}, Google Play: {has_google_play}, QR-Patrol: {has_qr_patrol}"
            return self.log_test("QR-Patrol Q1: Mobile App Store", overall_success, details)
            
        except Exception as e:
            return self.log_test("QR-Patrol Q1: Mobile App Store", False, f"- Error: {str(e)}")

    def test_qr2_subscription_plan_tiers(self) -> bool:
        """Q2: Name the available subscription plan tiers"""
        try:
            query = "Name the available subscription plan tiers"
            print(f"🎯 Testing QR-Patrol Q2: '{query}'")
            
            data = self.query_api(query)
            answer = data.get('answer', '')
            
            # Should return Base Plan ($2.46/guard/month), Pro Plan ($4.91/guard/month), Gold Plan ($9.25/guard/month)
            has_base_plan = 'base plan' in answer.lower() and '2.46' in answer
            has_pro_plan = 'pro plan' in answer.lower() and '4.91' in answer
            has_gold_plan = 'gold plan' in answer.lower() and '9.25' in answer
            
            overall_success = has_base_plan and has_pro_plan and has_gold_plan
            details = f"- Base ($2.46): {has_base_plan}, Pro ($4.91): {has_pro_plan}, Gold ($9.25): {has_gold_plan}"
            return self.log_test("QR-Patrol Q2: Subscription Plan Tiers", overall_success, details)
            
        except Exception as e:
            return self.log_test("QR-Patrol Q2: Subscription Plan Tiers", False, f"- Error: {str(e)}")

    def test_qr3_virtual_checkpoint(self) -> bool:
        """Q3: What is a Virtual Checkpoint and when is it useful?"""
        try:
            query = "What is a Virtual Checkpoint and when is it useful?"
            print(f"🎯 Testing QR-Patrol Q3: '{query}'")
            
            data = self.query_api(query)
            answer = data.get('answer', '').lower()
            
            # Should explain digital checkpoint without physical QR codes/NFC/beacons, useful where physical checkpoints can't be installed
            has_virtual_checkpoint = 'virtual checkpoint' in answer
            has_digital_explanation = 'digital' in answer or 'without physical' in answer
            has_no_physical = any(term in answer for term in ['no physical', 'without qr', 'without nfc', 'without beacon'])
            has_useful_explanation = any(term in answer for term in ['cannot be installed', 'can\'t be installed', 'where physical'])
            
            overall_success = has_virtual_checkpoint and (has_digital_explanation or has_no_physical) and has_useful_explanation
            details = f"- Virtual checkpoint: {has_virtual_checkpoint}, Digital/No physical: {has_digital_explanation or has_no_physical}, Useful when: {has_useful_explanation}"
            return self.log_test("QR-Patrol Q3: Virtual Checkpoint", overall_success, details)
            
        except Exception as e:
            return self.log_test("QR-Patrol Q3: Virtual Checkpoint", False, f"- Error: {str(e)}")

    def test_qr4_ios_android_apps(self) -> bool:
        """Q4: Are there iOS/Android apps mentioned on the site?"""
        try:
            query = "Are there iOS/Android apps mentioned on the site?"
            print(f"🎯 Testing QR-Patrol Q4: '{query}'")
            
            data = self.query_api(query)
            answer = data.get('answer', '').lower()
            
            # Should confirm native iOS/Android applications available
            has_ios = 'ios' in answer
            has_android = 'android' in answer
            has_native_apps = 'native' in answer or 'applications' in answer or 'mobile app' in answer
            has_available = 'available' in answer
            
            overall_success = has_ios and has_android and (has_native_apps or has_available)
            details = f"- iOS: {has_ios}, Android: {has_android}, Native/Available: {has_native_apps or has_available}"
            return self.log_test("QR-Patrol Q4: iOS/Android Apps", overall_success, details)
            
        except Exception as e:
            return self.log_test("QR-Patrol Q4: iOS/Android Apps", False, f"- Error: {str(e)}")

    def test_qr5_shift_changes_swaps(self) -> bool:
        """Q5: Can employees request shift changes/swaps through the app?"""
        try:
            query = "Can employees request shift changes/swaps through the app?"
            print(f"🎯 Testing QR-Patrol Q5: '{query}'")
            
            data = self.query_api(query)
            answer = data.get('answer', '').lower()
            
            # Should mention shift swap functionality subject to manager approval
            has_shift_swap = 'shift swap' in answer or 'shift change' in answer
            has_employees_request = 'employees' in answer and ('request' in answer or 'can' in answer)
            has_manager_approval = 'manager approval' in answer or 'approval' in answer or 'subject to' in answer
            
            overall_success = has_shift_swap and has_employees_request and has_manager_approval
            details = f"- Shift swap: {has_shift_swap}, Employee request: {has_employees_request}, Manager approval: {has_manager_approval}"
            return self.log_test("QR-Patrol Q5: Shift Changes/Swaps", overall_success, details)
            
        except Exception as e:
            return self.log_test("QR-Patrol Q5: Shift Changes/Swaps", False, f"- Error: {str(e)}")

    def test_qr6_privacy_security_statement(self) -> bool:
        """Q6: Identify any privacy/security statement and the main promise it makes"""
        try:
            query = "Identify any privacy/security statement and the main promise it makes"
            print(f"🎯 Testing QR-Patrol Q6: '{query}'")
            
            data = self.query_api(query)
            answer = data.get('answer', '').lower()
            
            # Should mention data protection, encrypted communications, secure operations
            has_privacy_security = 'privacy' in answer or 'security' in answer
            has_data_protection = 'data protection' in answer or 'protect' in answer
            has_encrypted = 'encrypted' in answer or 'encryption' in answer
            has_secure_operations = 'secure' in answer
            
            overall_success = has_privacy_security and (has_data_protection or has_encrypted or has_secure_operations)
            details = f"- Privacy/Security: {has_privacy_security}, Data protection: {has_data_protection}, Encrypted: {has_encrypted}, Secure: {has_secure_operations}"
            return self.log_test("QR-Patrol Q6: Privacy/Security Statement", overall_success, details)
            
        except Exception as e:
            return self.log_test("QR-Patrol Q6: Privacy/Security Statement", False, f"- Error: {str(e)}")

    def test_qr7_patrol_steps(self) -> bool:
        """Q7: Give the high-level steps to start a patrol on mobile (Start → Scan → End)"""
        try:
            query = "Give the high-level steps to start a patrol on mobile (Start → Scan → End)"
            print(f"🎯 Testing QR-Patrol Q7: '{query}'")
            
            data = self.query_api(query)
            answer = data.get('answer', '').lower()
            
            # Should provide 3-step process: Start Patrol → Scan Checkpoints → End Patrol
            has_start_patrol = 'start patrol' in answer
            has_scan_checkpoints = 'scan checkpoint' in answer or 'scan' in answer
            has_end_patrol = 'end patrol' in answer
            has_three_steps = has_start_patrol and has_scan_checkpoints and has_end_patrol
            
            overall_success = has_three_steps
            details = f"- Start: {has_start_patrol}, Scan: {has_scan_checkpoints}, End: {has_end_patrol}"
            return self.log_test("QR-Patrol Q7: Patrol Steps", overall_success, details)
            
        except Exception as e:
            return self.log_test("QR-Patrol Q7: Patrol Steps", False, f"- Error: {str(e)}")

    def test_qr8_record_incident_media(self) -> bool:
        """Q8: How do you record an incident and what media types are supported?"""
        try:
            query = "How do you record an incident and what media types are supported?"
            print(f"🎯 Testing QR-Patrol Q8: '{query}'")
            
            data = self.query_api(query)
            answer = data.get('answer', '').lower()
            
            # Should mention photos, voice recordings, text notes, GPS location, timestamp
            has_photos = 'photos' in answer or 'images' in answer
            has_voice = 'voice' in answer or 'audio' in answer
            has_text_notes = 'text' in answer or 'notes' in answer
            has_gps = 'gps' in answer or 'location' in answer
            has_timestamp = 'timestamp' in answer or 'time' in answer
            
            media_types_count = sum([has_photos, has_voice, has_text_notes, has_gps, has_timestamp])
            overall_success = media_types_count >= 3  # At least 3 media types mentioned
            
            details = f"- Photos: {has_photos}, Voice: {has_voice}, Text: {has_text_notes}, GPS: {has_gps}, Timestamp: {has_timestamp} ({media_types_count}/5)"
            return self.log_test("QR-Patrol Q8: Record Incident Media", overall_success, details)
            
        except Exception as e:
            return self.log_test("QR-Patrol Q8: Record Incident Media", False, f"- Error: {str(e)}")

    def test_qr9_download_mobile_apps(self) -> bool:
        """Q9: Where do the docs point users to download the mobile apps?"""
        try:
            query = "Where do the docs point users to download the mobile apps?"
            print(f"🎯 Testing QR-Patrol Q9: '{query}'")
            
            data = self.query_api(query)
            answer = data.get('answer', '').lower()
            
            # Should direct to iOS App Store and Google Play Store
            has_app_store = 'app store' in answer or 'ios app store' in answer
            has_google_play = 'google play' in answer or 'play store' in answer
            has_official_stores = 'official' in answer or 'stores' in answer
            
            overall_success = has_app_store and has_google_play
            details = f"- App Store: {has_app_store}, Google Play: {has_google_play}, Official: {has_official_stores}"
            return self.log_test("QR-Patrol Q9: Download Mobile Apps", overall_success, details)
            
        except Exception as e:
            return self.log_test("QR-Patrol Q9: Download Mobile Apps", False, f"- Error: {str(e)}")

    def test_qr10_microsoft_entra_signin(self) -> bool:
        """Q10: Is Microsoft/Entra (Azure AD) sign-in supported when enabled?"""
        try:
            query = "Is Microsoft/Entra (Azure AD) sign-in supported when enabled?"
            print(f"🎯 Testing QR-Patrol Q10: '{query}'")
            
            data = self.query_api(query)
            answer = data.get('answer', '').lower()
            
            # Should confirm Azure AD/Entra support when enabled by administrators
            has_azure_ad = 'azure ad' in answer or 'azure' in answer
            has_entra = 'entra' in answer
            has_microsoft = 'microsoft' in answer
            has_supported = 'supported' in answer or 'support' in answer
            has_enabled = 'enabled' in answer
            has_administrators = 'administrator' in answer or 'admin' in answer
            
            overall_success = (has_azure_ad or has_entra or has_microsoft) and has_supported and (has_enabled or has_administrators)
            details = f"- Azure/Entra/Microsoft: {has_azure_ad or has_entra or has_microsoft}, Supported: {has_supported}, Enabled/Admin: {has_enabled or has_administrators}"
            return self.log_test("QR-Patrol Q10: Microsoft/Entra Sign-in", overall_success, details)
            
        except Exception as e:
            return self.log_test("QR-Patrol Q10: Microsoft/Entra Sign-in", False, f"- Error: {str(e)}")

    # WORKEEN LEARNING CENTER QUESTIONS (4 questions)
    
    def test_w11_define_spot(self) -> bool:
        """Q11: Define a Spot and how it's used"""
        try:
            query = "Define a Spot and how it's used"
            print(f"🎯 Testing Workeen Q11: '{query}'")
            
            data = self.query_api(query)
            answer = data.get('answer', '').lower()
            
            # Should explain specific workplace location within Client premises for location-based scheduling
            has_spot_definition = 'spot' in answer
            has_workplace_location = 'workplace location' in answer or 'specific location' in answer
            has_client_premises = 'client' in answer and 'premises' in answer
            has_location_based = 'location-based' in answer or 'scheduling' in answer
            
            overall_success = has_spot_definition and (has_workplace_location or has_client_premises) and has_location_based
            details = f"- Spot definition: {has_spot_definition}, Workplace location: {has_workplace_location}, Client premises: {has_client_premises}, Location-based: {has_location_based}"
            return self.log_test("Workeen Q11: Define Spot", overall_success, details)
            
        except Exception as e:
            return self.log_test("Workeen Q11: Define Spot", False, f"- Error: {str(e)}")

    def test_w12_availability_preference_types(self) -> bool:
        """Q12: Which availability/preference types (and colors) does the guide list?"""
        try:
            query = "Which availability/preference types (and colors) does the guide list?"
            print(f"🎯 Testing Workeen Q12: '{query}'")
            
            data = self.query_api(query)
            answer = data.get('answer', '').lower()
            
            # Should list Unavailable (Red), Preferred (Green), Not Preferred (Yellow), Available (blank)
            has_unavailable_red = 'unavailable' in answer and 'red' in answer
            has_preferred_green = 'preferred' in answer and 'green' in answer
            has_not_preferred_yellow = 'not preferred' in answer and 'yellow' in answer
            has_available_blank = 'available' in answer and ('blank' in answer or 'no color' in answer)
            
            types_count = sum([has_unavailable_red, has_preferred_green, has_not_preferred_yellow, has_available_blank])
            overall_success = types_count >= 3  # At least 3 of 4 types mentioned
            
            details = f"- Unavailable(Red): {has_unavailable_red}, Preferred(Green): {has_preferred_green}, Not Preferred(Yellow): {has_not_preferred_yellow}, Available(Blank): {has_available_blank} ({types_count}/4)"
            return self.log_test("Workeen Q12: Availability/Preference Types", overall_success, details)
            
        except Exception as e:
            return self.log_test("Workeen Q12: Availability/Preference Types", False, f"- Error: {str(e)}")

    def test_w13_feasible_schedule(self) -> bool:
        """Q13: How does the guide define a feasible schedule?"""
        try:
            query = "How does the guide define a feasible schedule?"
            print(f"🎯 Testing Workeen Q13: '{query}'")
            
            data = self.query_api(query)
            answer = data.get('answer', '').lower()
            
            # Should mention no Hard violations and no unassigned shifts
            has_feasible_schedule = 'feasible schedule' in answer
            has_no_hard_violations = 'no hard violations' in answer or 'hard constraint violations' in answer
            has_no_unassigned = 'no unassigned shifts' in answer or 'unassigned' in answer
            
            overall_success = has_feasible_schedule and (has_no_hard_violations or has_no_unassigned)
            details = f"- Feasible schedule: {has_feasible_schedule}, No hard violations: {has_no_hard_violations}, No unassigned: {has_no_unassigned}"
            return self.log_test("Workeen Q13: Feasible Schedule", overall_success, details)
            
        except Exception as e:
            return self.log_test("Workeen Q13: Feasible Schedule", False, f"- Error: {str(e)}")

    def test_w14_deletion_constraints(self) -> bool:
        """Q14: What deletion constraints does the guide note for Spots/Locations that are linked/used?"""
        try:
            query = "What deletion constraints does the guide note for Spots/Locations that are linked/used?"
            print(f"🎯 Testing Workeen Q14: '{query}'")
            
            data = self.query_api(query)
            answer = data.get('answer', '').lower()
            
            # Should mention cannot delete if linked to templates/shifts or contains dependencies
            has_deletion_constraints = 'deletion constraints' in answer or 'cannot delete' in answer or 'can\'t delete' in answer
            has_linked_templates = 'linked to templates' in answer or 'templates' in answer
            has_linked_shifts = 'linked to shifts' in answer or 'shifts' in answer
            has_dependencies = 'dependencies' in answer or 'contains' in answer
            
            overall_success = has_deletion_constraints and (has_linked_templates or has_linked_shifts or has_dependencies)
            details = f"- Deletion constraints: {has_deletion_constraints}, Templates: {has_linked_templates}, Shifts: {has_linked_shifts}, Dependencies: {has_dependencies}"
            return self.log_test("Workeen Q14: Deletion Constraints", overall_success, details)
            
        except Exception as e:
            return self.log_test("Workeen Q14: Deletion Constraints", False, f"- Error: {str(e)}")

    def run_learning_center_tests(self) -> Dict[str, Any]:
        """Run all Learning Center tests"""
        print("🎓 Starting QR-Patrol and Workeen Learning Center Testing")
        print("=" * 70)
        
        start_time = time.time()
        
        # QR-PATROL LEARNING CENTER TESTS (10 questions)
        print("\n🔍 Testing QR-PATROL LEARNING CENTER Questions (10 questions)...")
        self.test_qr1_mobile_app_store()
        self.test_qr2_subscription_plan_tiers()
        self.test_qr3_virtual_checkpoint()
        self.test_qr4_ios_android_apps()
        self.test_qr5_shift_changes_swaps()
        self.test_qr6_privacy_security_statement()
        self.test_qr7_patrol_steps()
        self.test_qr8_record_incident_media()
        self.test_qr9_download_mobile_apps()
        self.test_qr10_microsoft_entra_signin()
        
        # WORKEEN LEARNING CENTER TESTS (4 questions)
        print("\n📊 Testing WORKEEN LEARNING CENTER Questions (4 questions)...")
        self.test_w11_define_spot()
        self.test_w12_availability_preference_types()
        self.test_w13_feasible_schedule()
        self.test_w14_deletion_constraints()
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Calculate results
        success_rate = (self.tests_passed / self.tests_run) * 100 if self.tests_run > 0 else 0
        
        print("\n" + "=" * 70)
        print("📊 LEARNING CENTER TEST RESULTS SUMMARY")
        print("=" * 70)
        print(f"Total Tests Run: {self.tests_run}")
        print(f"Tests Passed: {self.tests_passed}")
        print(f"Tests Failed: {self.tests_run - self.tests_passed}")
        print(f"Success Rate: {success_rate:.1f}%")
        print(f"Duration: {duration:.2f} seconds")
        
        if success_rate >= 85:
            print("🎉 EXCELLENT: Learning Center integration is working very well!")
        elif success_rate >= 70:
            print("✅ GOOD: Learning Center integration is working well with minor issues")
        elif success_rate >= 50:
            print("⚠️  MODERATE: Learning Center integration has some issues that need attention")
        else:
            print("❌ POOR: Learning Center integration needs significant improvement")
        
        return {
            'total_tests': self.tests_run,
            'passed_tests': self.tests_passed,
            'failed_tests': self.tests_run - self.tests_passed,
            'success_rate': success_rate,
            'duration': duration,
            'status': 'excellent' if success_rate >= 85 else 'good' if success_rate >= 70 else 'moderate' if success_rate >= 50 else 'poor'
        }

if __name__ == "__main__":
    tester = LearningCenterTester()
    results = tester.run_learning_center_tests()
    
    # Exit with appropriate code
    if results['success_rate'] >= 70:
        sys.exit(0)  # Success
    else:
        sys.exit(1)  # Failure