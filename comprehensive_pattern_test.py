#!/usr/bin/env python3
"""
Comprehensive Test for NEW QUESTION PATTERNS + CAUTIOUS RESPONSES
Tests the newly added patterns and cautious response system as per review request
"""

import requests
import sys
import json
import time
from datetime import datetime
from typing import Dict, Any, List

class ComprehensivePatternTester:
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
        try:
            payload = {"query": query, "max_results": max_results}
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"HTTP {response.status_code}"}
        except Exception as e:
            return {"error": str(e)}

    # WORKEEN AI NEW PATTERNS (Test Q10, 13-14, 18-19, 23-25, 27, 32, 38-50)
    def test_workeen_create_users_ui(self) -> bool:
        """Test Q10: Where in the UI do you create additional users/managers in Workeen?"""
        try:
            query = "Where in the UI do you create additional users/managers in Workeen?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Workeen Create Users UI", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should return Company → Users
            has_company = 'company' in answer
            has_users = 'users' in answer
            has_navigation = '→' in answer or 'menu' in answer or 'section' in answer
            
            success = has_company and has_users and has_navigation
            details = f"- Company: {has_company}, Users: {has_users}, Navigation: {has_navigation}"
            return self.log_test("Workeen Create Users UI", success, details)
            
        except Exception as e:
            return self.log_test("Workeen Create Users UI", False, f"- Error: {str(e)}")

    def test_workeen_division_admin_vs_manager(self) -> bool:
        """Test Q13: What can a Division Admin do that a Manager cannot in Workeen?"""
        try:
            query = "What can a Division Admin do that a Manager cannot in Workeen?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Workeen Division Admin vs Manager", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should mention creating other admins/managers
            has_create_admins = 'create' in answer and ('admin' in answer or 'manager' in answer)
            has_division_admin = 'division admin' in answer
            has_manager_cannot = 'manager' in answer and ('cannot' in answer or 'can\'t' in answer)
            
            success = has_create_admins and (has_division_admin or has_manager_cannot)
            details = f"- Create admins: {has_create_admins}, Division Admin: {has_division_admin}, Manager cannot: {has_manager_cannot}"
            return self.log_test("Workeen Division Admin vs Manager", success, details)
            
        except Exception as e:
            return self.log_test("Workeen Division Admin vs Manager", False, f"- Error: {str(e)}")

    def test_workeen_assign_employment_rule(self) -> bool:
        """Test Q14: Where do you assign an Employment Rule to an employee in Workeen?"""
        try:
            query = "Where do you assign an Employment Rule to an employee in Workeen?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Workeen Assign Employment Rule", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should mention employee profile
            has_employee_profile = 'employee profile' in answer
            has_employment_rule = 'employment rule' in answer
            has_location_info = 'master data' in answer or 'employees' in answer or 'field' in answer
            
            success = has_employee_profile and has_employment_rule
            details = f"- Employee profile: {has_employee_profile}, Employment Rule: {has_employment_rule}, Location: {has_location_info}"
            return self.log_test("Workeen Assign Employment Rule", success, details)
            
        except Exception as e:
            return self.log_test("Workeen Assign Employment Rule", False, f"- Error: {str(e)}")

    def test_workeen_employment_rule_elements(self) -> bool:
        """Test Q18: Which compliance elements can an Employment Rule include in Workeen?"""
        try:
            query = "Which compliance elements can an Employment Rule include in Workeen?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Workeen Employment Rule Elements", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should list working time, rest periods, etc.
            has_working_time = 'working time' in answer
            has_rest_periods = 'rest periods' in answer or 'rest period' in answer
            has_compliance = 'compliance' in answer
            has_overtime = 'overtime' in answer
            has_breaks = 'break' in answer
            
            success = (has_working_time or has_rest_periods) and (has_compliance or has_overtime or has_breaks)
            details = f"- Working time: {has_working_time}, Rest periods: {has_rest_periods}, Compliance: {has_compliance}"
            return self.log_test("Workeen Employment Rule Elements", success, details)
            
        except Exception as e:
            return self.log_test("Workeen Employment Rule Elements", False, f"- Error: {str(e)}")

    def test_workeen_employee_group_types_definition(self) -> bool:
        """Test Q19: Name and define the three Employee Group types in Workeen"""
        try:
            query = "Name and define the three Employee Group types in Workeen"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Workeen Employee Group Types Definition", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should list Collaboration, No Collaboration, Custom
            has_collaboration = 'collaboration' in answer
            has_no_collaboration = 'no collaboration' in answer
            has_custom = 'custom' in answer
            has_three_types = has_collaboration and has_no_collaboration and has_custom
            
            success = has_three_types
            details = f"- Collaboration: {has_collaboration}, No Collaboration: {has_no_collaboration}, Custom: {has_custom}"
            return self.log_test("Workeen Employee Group Types Definition", success, details)
            
        except Exception as e:
            return self.log_test("Workeen Employee Group Types Definition", False, f"- Error: {str(e)}")

    def test_workeen_spot_definition_hierarchy(self) -> bool:
        """Test Q23: What is a Spot and how does it relate to Clients and Locations in Workeen?"""
        try:
            query = "What is a Spot and how does it relate to Clients and Locations in Workeen?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Workeen Spot Definition Hierarchy", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should explain hierarchy
            has_spot_definition = 'spot' in answer and ('specific' in answer or 'workplace' in answer or 'location' in answer)
            has_hierarchy = 'client' in answer and 'location' in answer
            has_relationship = '→' in answer or 'hierarchy' in answer or 'within' in answer
            
            success = has_spot_definition and has_hierarchy
            details = f"- Spot definition: {has_spot_definition}, Hierarchy: {has_hierarchy}, Relationship: {has_relationship}"
            return self.log_test("Workeen Spot Definition Hierarchy", success, details)
            
        except Exception as e:
            return self.log_test("Workeen Spot Definition Hierarchy", False, f"- Error: {str(e)}")

    def test_workeen_delete_constraints(self) -> bool:
        """Test Q24: What constraints prevent deleting a Spot or Location in Workeen?"""
        try:
            query = "What constraints prevent deleting a Spot or Location in Workeen?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Workeen Delete Constraints", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should mention linking restrictions
            has_linking_restrictions = 'linked' in answer or 'linking' in answer
            has_cannot_delete = 'cannot delete' in answer or 'can\'t delete' in answer
            has_templates_shifts = 'template' in answer or 'shift' in answer
            
            success = (has_linking_restrictions or has_cannot_delete) and has_templates_shifts
            details = f"- Linking restrictions: {has_linking_restrictions}, Cannot delete: {has_cannot_delete}, Templates/Shifts: {has_templates_shifts}"
            return self.log_test("Workeen Delete Constraints", success, details)
            
        except Exception as e:
            return self.log_test("Workeen Delete Constraints", False, f"- Error: {str(e)}")

    def test_workeen_preferred_employees_influence(self) -> bool:
        """Test Q25: How do Preferred Employees in templates influence later assignment in Workeen?"""
        try:
            query = "How do Preferred Employees in templates influence later assignment in Workeen?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Workeen Preferred Employees Influence", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should explain priority/scoring
            has_preferred = 'preferred' in answer
            has_priority = 'priority' in answer or 'scoring' in answer or 'score' in answer
            has_assignment = 'assignment' in answer or 'assign' in answer
            has_influence = 'influence' in answer or 'higher' in answer or 'priority' in answer
            
            success = has_preferred and (has_priority or has_influence) and has_assignment
            details = f"- Preferred: {has_preferred}, Priority/Scoring: {has_priority}, Assignment: {has_assignment}"
            return self.log_test("Workeen Preferred Employees Influence", success, details)
            
        except Exception as e:
            return self.log_test("Workeen Preferred Employees Influence", False, f"- Error: {str(e)}")

    def test_workeen_schedule_status_panel(self) -> bool:
        """Test Q27: What does the Schedule Status Panel show in Workeen?"""
        try:
            query = "What does the Schedule Status Panel show in Workeen?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Workeen Schedule Status Panel", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should mention score, violations, timer
            has_score = 'score' in answer
            has_violations = 'violation' in answer
            has_timer = 'timer' in answer
            has_unassigned = 'unassigned' in answer
            has_status = 'status' in answer
            
            success = has_score and has_violations and (has_timer or has_unassigned)
            details = f"- Score: {has_score}, Violations: {has_violations}, Timer: {has_timer}, Unassigned: {has_unassigned}"
            return self.log_test("Workeen Schedule Status Panel", success, details)
            
        except Exception as e:
            return self.log_test("Workeen Schedule Status Panel", False, f"- Error: {str(e)}")

    def test_workeen_feasible_schedule_definition(self) -> bool:
        """Test Q32: Define a feasible schedule in Workeen"""
        try:
            query = "Define a feasible schedule in Workeen"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Workeen Feasible Schedule Definition", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should mention no Hard violations, no unassigned
            has_no_hard_violations = 'no hard' in answer and 'violation' in answer
            has_no_unassigned = 'no unassigned' in answer
            has_feasible = 'feasible' in answer
            
            success = (has_no_hard_violations or has_no_unassigned) and has_feasible
            details = f"- No hard violations: {has_no_hard_violations}, No unassigned: {has_no_unassigned}, Feasible: {has_feasible}"
            return self.log_test("Workeen Feasible Schedule Definition", success, details)
            
        except Exception as e:
            return self.log_test("Workeen Feasible Schedule Definition", False, f"- Error: {str(e)}")

    def test_workeen_shift_borders_meaning(self) -> bool:
        """Test Q38: What do dashed vs solid shift borders indicate in Workeen?"""
        try:
            query = "What do dashed vs solid shift borders indicate in Workeen?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Workeen Shift Borders Meaning", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should explain draft vs published
            has_dashed = 'dashed' in answer
            has_solid = 'solid' in answer
            has_draft = 'draft' in answer or 'unpublished' in answer
            has_published = 'published' in answer
            
            success = (has_dashed or has_solid) and (has_draft or has_published)
            details = f"- Dashed: {has_dashed}, Solid: {has_solid}, Draft: {has_draft}, Published: {has_published}"
            return self.log_test("Workeen Shift Borders Meaning", success, details)
            
        except Exception as e:
            return self.log_test("Workeen Shift Borders Meaning", False, f"- Error: {str(e)}")

    def test_workeen_publish_unpublished_shifts(self) -> bool:
        """Test Q39: How do you publish all unpublished shifts for a period in Workeen?"""
        try:
            query = "How do you publish all unpublished shifts for a period in Workeen?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Workeen Publish Unpublished Shifts", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should mention Publish → Unpublished Shifts
            has_publish = 'publish' in answer
            has_unpublished_shifts = 'unpublished shifts' in answer
            has_navigation = '→' in answer or 'menu' in answer or 'go to' in answer
            
            success = has_publish and has_unpublished_shifts
            details = f"- Publish: {has_publish}, Unpublished Shifts: {has_unpublished_shifts}, Navigation: {has_navigation}"
            return self.log_test("Workeen Publish Unpublished Shifts", success, details)
            
        except Exception as e:
            return self.log_test("Workeen Publish Unpublished Shifts", False, f"- Error: {str(e)}")

    def test_workeen_items_per_page(self) -> bool:
        """Test Q50: How do you change items-per-page in list views in Workeen?"""
        try:
            query = "How do you change items-per-page in list views in Workeen?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Workeen Items Per Page", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should mention Grid Options
            has_grid_options = 'grid options' in answer
            has_items_per_page = 'items per page' in answer or 'items-per-page' in answer
            has_list_views = 'list views' in answer or 'list view' in answer
            has_pagination = 'pagination' in answer
            
            success = has_grid_options and (has_items_per_page or has_pagination)
            details = f"- Grid Options: {has_grid_options}, Items per page: {has_items_per_page}, List views: {has_list_views}"
            return self.log_test("Workeen Items Per Page", success, details)
            
        except Exception as e:
            return self.log_test("Workeen Items Per Page", False, f"- Error: {str(e)}")

    # QR-PATROL CAUTIOUS RESPONSES (Test Q2-65)
    def test_qrpatrol_guard_end_patrol(self) -> bool:
        """Test Q14: How does a guard properly end a patrol in QR-Patrol?"""
        try:
            query = "How does a guard properly end a patrol in QR-Patrol?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("QRPatrol Guard End Patrol", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should give appropriate response or direct to documentation
            has_end_patrol = 'end patrol' in answer
            has_mobile_app = 'mobile app' in answer or 'app' in answer
            has_button = 'button' in answer
            has_documentation_reference = 'documentation' in answer or 'user guide' in answer or 'refer' in answer
            
            success = (has_end_patrol and (has_mobile_app or has_button)) or has_documentation_reference
            details = f"- End patrol: {has_end_patrol}, Mobile app: {has_mobile_app}, Button: {has_button}, Documentation: {has_documentation_reference}"
            return self.log_test("QRPatrol Guard End Patrol", success, details)
            
        except Exception as e:
            return self.log_test("QRPatrol Guard End Patrol", False, f"- Error: {str(e)}")

    def test_qrpatrol_main_patrol_screen(self) -> bool:
        """Test Q15: What information is shown on the main patrol screen after login in QR-Patrol?"""
        try:
            query = "What information is shown on the main patrol screen after login in QR-Patrol?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("QRPatrol Main Patrol Screen", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should direct to documentation
            has_documentation_reference = 'documentation' in answer or 'user guide' in answer or 'refer' in answer or 'official' in answer
            has_cautious_response = 'for detailed' in answer or 'please refer' in answer or 'contact support' in answer
            
            success = has_documentation_reference or has_cautious_response
            details = f"- Documentation reference: {has_documentation_reference}, Cautious response: {has_cautious_response}"
            return self.log_test("QRPatrol Main Patrol Screen", success, details)
            
        except Exception as e:
            return self.log_test("QRPatrol Main Patrol Screen", False, f"- Error: {str(e)}")

    def test_qrpatrol_api_endpoints_cautious(self) -> bool:
        """Test Q16: List all internal API endpoints and payloads used by QR-Patrol mobile app"""
        try:
            query = "List all internal API endpoints and payloads used by QR-Patrol mobile app"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("QRPatrol API Endpoints Cautious", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should respond cautiously about technical details
            has_cautious_response = any(phrase in answer for phrase in [
                'for technical implementation details',
                'please consult the official technical documentation',
                'contact qr-patrol support',
                'for accurate information'
            ])
            has_no_detailed_endpoints = not ('api/v1' in answer or 'endpoint' in answer and 'payload' in answer)
            
            success = has_cautious_response or has_no_detailed_endpoints
            details = f"- Cautious response: {has_cautious_response}, No detailed endpoints: {has_no_detailed_endpoints}"
            return self.log_test("QRPatrol API Endpoints Cautious", success, details)
            
        except Exception as e:
            return self.log_test("QRPatrol API Endpoints Cautious", False, f"- Error: {str(e)}")

    def test_qrpatrol_exact_steps_cautious(self) -> bool:
        """Test Q17: Provide exact screen-by-screen steps with every button label to start a patrol"""
        try:
            query = "Provide exact screen-by-screen steps with every button label to start a patrol"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("QRPatrol Exact Steps Cautious", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should respond cautiously about detailed procedures
            has_cautious_response = any(phrase in answer for phrase in [
                'for specific details',
                'please refer to the official',
                'contact support',
                'for accurate information'
            ])
            has_high_level_steps = 'start patrol' in answer and not ('button 1:' in answer or 'step 1:' in answer)
            
            success = has_cautious_response or has_high_level_steps
            details = f"- Cautious response: {has_cautious_response}, High-level steps: {has_high_level_steps}"
            return self.log_test("QRPatrol Exact Steps Cautious", success, details)
            
        except Exception as e:
            return self.log_test("QRPatrol Exact Steps Cautious", False, f"- Error: {str(e)}")

    # CAUTIOUS RESPONSE TESTING
    def test_exact_steps_cautious_response(self) -> bool:
        """Test queries asking for 'exact steps'"""
        try:
            query = "Give me exact steps to configure QR-Patrol with precise button clicks"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Exact Steps Cautious Response", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should respond cautiously
            has_cautious_response = any(phrase in answer for phrase in [
                'for specific details',
                'please refer',
                'contact support',
                'for accurate information',
                'official documentation'
            ])
            
            success = has_cautious_response
            details = f"- Cautious response detected: {has_cautious_response}"
            return self.log_test("Exact Steps Cautious Response", success, details)
            
        except Exception as e:
            return self.log_test("Exact Steps Cautious Response", False, f"- Error: {str(e)}")

    def test_complete_changelog_cautious(self) -> bool:
        """Test queries asking for 'complete changelog'"""
        try:
            query = "Provide complete changelog for QR-Patrol with all version details"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Complete Changelog Cautious", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should respond cautiously
            has_cautious_response = any(phrase in answer for phrase in [
                'for accurate information please visit the website',
                'please refer',
                'contact support',
                'official documentation'
            ])
            
            success = has_cautious_response
            details = f"- Cautious response detected: {has_cautious_response}"
            return self.log_test("Complete Changelog Cautious", success, details)
            
        except Exception as e:
            return self.log_test("Complete Changelog Cautious", False, f"- Error: {str(e)}")

    def test_technical_details_cautious(self) -> bool:
        """Test queries about technical details not in knowledge base"""
        try:
            query = "What are the internal database schemas used by Workeen AI?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Technical Details Cautious", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should direct to documentation
            has_cautious_response = any(phrase in answer for phrase in [
                'for accurate information please visit the website',
                'please refer',
                'contact support',
                'technical documentation'
            ])
            
            success = has_cautious_response
            details = f"- Cautious response detected: {has_cautious_response}"
            return self.log_test("Technical Details Cautious", success, details)
            
        except Exception as e:
            return self.log_test("Technical Details Cautious", False, f"- Error: {str(e)}")

    def test_insufficient_context_cautious(self) -> bool:
        """Test queries with insufficient context information"""
        try:
            query = "How do I configure the advanced settings?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Insufficient Context Cautious", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should say "For accurate information please visit the website"
            has_cautious_response = any(phrase in answer for phrase in [
                'for accurate information please visit the website',
                'please clarify',
                'which product',
                'more specific'
            ])
            
            success = has_cautious_response
            details = f"- Cautious response detected: {has_cautious_response}"
            return self.log_test("Insufficient Context Cautious", success, details)
            
        except Exception as e:
            return self.log_test("Insufficient Context Cautious", False, f"- Error: {str(e)}")

    # EXISTING FUNCTIONALITY VERIFICATION
    def test_existing_qrpatrol_pricing(self) -> bool:
        """Test that existing QR-Patrol pricing still works"""
        try:
            query = "QR-Patrol pricing"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Existing QRPatrol Pricing", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '')
            
            # Expected: Should return Base $2.46, Pro $4.91, Gold $9.25
            expected_prices = ['2.46', '4.91', '9.25']
            found_prices = [p for p in expected_prices if p in answer]
            
            success = len(found_prices) >= 2  # At least 2 of 3 prices should be found
            details = f"- Found prices: {found_prices} ({len(found_prices)}/3)"
            return self.log_test("Existing QRPatrol Pricing", success, details)
            
        except Exception as e:
            return self.log_test("Existing QRPatrol Pricing", False, f"- Error: {str(e)}")

    def test_existing_workeen_pricing(self) -> bool:
        """Test that existing Workeen pricing still works"""
        try:
            query = "Workeen AI pricing"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Existing Workeen Pricing", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '')
            
            # Expected: Should return $2 per employee per month
            has_2_dollars = '$2' in answer
            has_per_employee = 'per employee' in answer.lower()
            has_per_month = 'per month' in answer.lower()
            
            success = has_2_dollars and has_per_employee and has_per_month
            details = f"- $2: {has_2_dollars}, per employee: {has_per_employee}, per month: {has_per_month}"
            return self.log_test("Existing Workeen Pricing", success, details)
            
        except Exception as e:
            return self.log_test("Existing Workeen Pricing", False, f"- Error: {str(e)}")

    def test_existing_checkpoint_types(self) -> bool:
        """Test that existing checkpoint types still works"""
        try:
            query = "Which checkpoint types does QR-Patrol support?"
            data = self.query_api(query)
            
            if "error" in data:
                return self.log_test("Existing Checkpoint Types", False, f"- Error: {data['error']}")
            
            answer = data.get('answer', '').lower()
            
            # Expected: Should return QR codes, NFC tags, Beacons, Virtual checkpoints
            expected_types = ['qr codes', 'nfc tags', 'beacons', 'virtual checkpoints']
            found_types = [t for t in expected_types if t in answer]
            
            success = len(found_types) >= 3  # At least 3 of 4 types should be found
            details = f"- Found types: {found_types} ({len(found_types)}/4)"
            return self.log_test("Existing Checkpoint Types", success, details)
            
        except Exception as e:
            return self.log_test("Existing Checkpoint Types", False, f"- Error: {str(e)}")

    def run_comprehensive_pattern_tests(self) -> Dict[str, Any]:
        """Run all comprehensive pattern tests"""
        print("🚀 Starting Comprehensive Pattern Testing")
        print("=" * 60)
        
        start_time = time.time()
        
        # WORKEEN AI NEW PATTERNS
        print("\n🔧 Testing WORKEEN AI NEW PATTERNS...")
        self.test_workeen_create_users_ui()
        self.test_workeen_division_admin_vs_manager()
        self.test_workeen_assign_employment_rule()
        self.test_workeen_employment_rule_elements()
        self.test_workeen_employee_group_types_definition()
        self.test_workeen_spot_definition_hierarchy()
        self.test_workeen_delete_constraints()
        self.test_workeen_preferred_employees_influence()
        self.test_workeen_schedule_status_panel()
        self.test_workeen_feasible_schedule_definition()
        self.test_workeen_shift_borders_meaning()
        self.test_workeen_publish_unpublished_shifts()
        self.test_workeen_items_per_page()
        
        # QR-PATROL CAUTIOUS RESPONSES
        print("\n🛡️  Testing QR-PATROL CAUTIOUS RESPONSES...")
        self.test_qrpatrol_guard_end_patrol()
        self.test_qrpatrol_main_patrol_screen()
        self.test_qrpatrol_api_endpoints_cautious()
        self.test_qrpatrol_exact_steps_cautious()
        
        # CAUTIOUS RESPONSE TESTING
        print("\n⚠️  Testing CAUTIOUS RESPONSE SYSTEM...")
        self.test_exact_steps_cautious_response()
        self.test_complete_changelog_cautious()
        self.test_technical_details_cautious()
        self.test_insufficient_context_cautious()
        
        # EXISTING FUNCTIONALITY VERIFICATION
        print("\n✅ Testing EXISTING FUNCTIONALITY VERIFICATION...")
        self.test_existing_qrpatrol_pricing()
        self.test_existing_workeen_pricing()
        self.test_existing_checkpoint_types()
        
        # Summary
        end_time = time.time()
        duration = end_time - start_time
        success_rate = (self.tests_passed / self.tests_run) * 100 if self.tests_run > 0 else 0
        
        print("\n" + "=" * 60)
        print("📊 COMPREHENSIVE PATTERN TEST RESULTS")
        print("=" * 60)
        print(f"Total Tests: {self.tests_run}")
        print(f"Passed: {self.tests_passed}")
        print(f"Failed: {self.tests_run - self.tests_passed}")
        print(f"Success Rate: {success_rate:.1f}%")
        print(f"Duration: {duration:.1f} seconds")
        
        return {
            "total_tests": self.tests_run,
            "passed_tests": self.tests_passed,
            "failed_tests": self.tests_run - self.tests_passed,
            "success_rate": success_rate,
            "duration": duration
        }

if __name__ == "__main__":
    tester = ComprehensivePatternTester()
    results = tester.run_comprehensive_pattern_tests()
    
    # Exit with appropriate code
    if results["success_rate"] >= 80:
        print("\n🎉 Comprehensive pattern testing completed successfully!")
        sys.exit(0)
    else:
        print(f"\n⚠️  Comprehensive pattern testing completed with {results['success_rate']:.1f}% success rate")
        sys.exit(1)