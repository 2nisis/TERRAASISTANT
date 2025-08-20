#!/usr/bin/env python3
"""
Comprehensive Backend API Testing for RAG Assistant System
Tests all endpoints and RAG functionality for Terracom SA system
"""

import requests
import sys
import json
import time
from datetime import datetime
from typing import Dict, Any, List

class RAGAssistantTester:
    def __init__(self, base_url="https://smart-terracom.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.tests_run = 0
        self.tests_passed = 0
        self.scraped_data = None
        
    def log_test(self, name: str, success: bool, details: str = ""):
        """Log test results"""
        self.tests_run += 1
        if success:
            self.tests_passed += 1
            print(f"✅ {name}: PASSED {details}")
        else:
            print(f"❌ {name}: FAILED {details}")
        return success

    def test_health_check(self) -> bool:
        """Test basic health check endpoint"""
        try:
            response = requests.get(f"{self.api_url}/", timeout=10)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                message = data.get('message', '')
                expected_keywords = ['RAG', 'Assistant', 'API']
                has_keywords = any(keyword in message for keyword in expected_keywords)
                return self.log_test("Health Check", has_keywords, f"- Status: {response.status_code}, Message: {message}")
            else:
                return self.log_test("Health Check", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Health Check", False, f"- Error: {str(e)}")

    def test_stats_endpoint(self) -> bool:
        """Test system statistics endpoint"""
        try:
            response = requests.get(f"{self.api_url}/stats", timeout=10)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                required_fields = ['scraped_websites', 'total_queries', 'vector_index_size', 'companies']
                has_all_fields = all(field in data for field in required_fields)
                
                companies = data.get('companies', [])
                expected_companies = ['Terracom SA', 'Workeen.ai', 'QRPatrol']
                has_expected_companies = all(company in companies for company in expected_companies)
                
                overall_success = has_all_fields and has_expected_companies
                details = f"- Fields: {list(data.keys())}, Companies: {companies}"
                return self.log_test("Stats Endpoint", overall_success, details)
            else:
                return self.log_test("Stats Endpoint", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Stats Endpoint", False, f"- Error: {str(e)}")

    def test_scrape_endpoint(self) -> bool:
        """Test web scraping functionality"""
        try:
            print("🕷️  Starting web scraping test (this may take 30-60 seconds)...")
            response = requests.post(f"{self.api_url}/scrape", timeout=120)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                scraped_sites = data.get('scraped_sites', [])
                expected_count = 3  # Should scrape 3 websites
                
                success = len(scraped_sites) == expected_count
                details = f"- Scraped {len(scraped_sites)}/3 sites: {[site.get('company') for site in scraped_sites]}"
                return self.log_test("Scrape Endpoint", success, details)
            else:
                return self.log_test("Scrape Endpoint", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Scrape Endpoint", False, f"- Error: {str(e)}")

    def test_scraped_content_endpoint(self) -> bool:
        """Test scraped content retrieval"""
        try:
            response = requests.get(f"{self.api_url}/scraped-content", timeout=10)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                content = data.get('content', [])
                count = data.get('count', 0)
                
                # Store for later use in RAG tests
                self.scraped_data = content
                
                success = count > 0 and len(content) > 0
                details = f"- Found {count} scraped documents"
                return self.log_test("Scraped Content Endpoint", success, details)
            else:
                return self.log_test("Scraped Content Endpoint", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Scraped Content Endpoint", False, f"- Error: {str(e)}")

    def test_rag_query_basic(self) -> bool:
        """Test basic RAG query functionality"""
        try:
            query = "What is Terracom SA?"
            payload = {"query": query, "max_results": 5}
            
            print(f"🔍 Testing RAG query: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                required_fields = ['query', 'answer', 'sources', 'retrieved_chunks']
                has_all_fields = all(field in data for field in required_fields)
                
                answer = data.get('answer', '')
                sources = data.get('sources', [])
                chunks = data.get('retrieved_chunks', [])
                
                # Check if answer is meaningful (not empty and contains relevant keywords)
                has_meaningful_answer = len(answer) > 50
                has_sources = len(sources) > 0
                has_chunks = len(chunks) > 0
                
                overall_success = has_all_fields and has_meaningful_answer and has_sources and has_chunks
                details = f"- Answer length: {len(answer)}, Sources: {len(sources)}, Chunks: {len(chunks)}"
                return self.log_test("RAG Query Basic", overall_success, details)
            else:
                return self.log_test("RAG Query Basic", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("RAG Query Basic", False, f"- Error: {str(e)}")

    def test_rag_query_workeen(self) -> bool:
        """Test RAG query about Workeen.ai"""
        try:
            query = "What services does Workeen.ai offer?"
            payload = {"query": query, "max_results": 5}
            
            print(f"🔍 Testing Workeen.ai query: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                sources = data.get('sources', [])
                
                # Check if answer mentions Workeen.ai
                mentions_workeen = 'workeen' in answer
                has_sources = len(sources) > 0
                
                # Check if sources include Workeen.ai
                workeen_sources = [s for s in sources if 'workeen' in s.get('company', '').lower()]
                has_workeen_sources = len(workeen_sources) > 0
                
                overall_success = mentions_workeen and has_sources and has_workeen_sources
                details = f"- Mentions Workeen: {mentions_workeen}, Sources: {len(sources)}, Workeen sources: {len(workeen_sources)}"
                return self.log_test("RAG Query Workeen", overall_success, details)
            else:
                return self.log_test("RAG Query Workeen", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("RAG Query Workeen", False, f"- Error: {str(e)}")

    def test_rag_query_qrpatrol(self) -> bool:
        """Test RAG query about QRPatrol"""
        try:
            query = "How does QRPatrol work?"
            payload = {"query": query, "max_results": 5}
            
            print(f"🔍 Testing QRPatrol query: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                sources = data.get('sources', [])
                
                # Check if answer mentions QRPatrol
                mentions_qrpatrol = 'qrpatrol' in answer or 'qr patrol' in answer
                has_sources = len(sources) > 0
                
                overall_success = mentions_qrpatrol and has_sources
                details = f"- Mentions QRPatrol: {mentions_qrpatrol}, Sources: {len(sources)}"
                return self.log_test("RAG Query QRPatrol", overall_success, details)
            else:
                return self.log_test("RAG Query QRPatrol", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("RAG Query QRPatrol", False, f"- Error: {str(e)}")

    def test_company_comparison(self) -> bool:
        """Test company comparison functionality"""
        try:
            criteria = "services offered"
            payload = {"criteria": criteria, "companies": ["Workeen.ai", "QRPatrol", "Terracom SA"]}
            
            print(f"⚖️  Testing company comparison: '{criteria}'")
            response = requests.post(f"{self.api_url}/compare", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                required_fields = ['criteria', 'companies', 'comparison', 'sources_used']
                has_all_fields = all(field in data for field in required_fields)
                
                comparison = data.get('comparison', '')
                sources_used = data.get('sources_used', 0)
                companies = data.get('companies', [])
                
                has_meaningful_comparison = len(comparison) > 100
                has_sources = sources_used > 0
                has_all_companies = len(companies) == 3
                
                overall_success = has_all_fields and has_meaningful_comparison and has_sources and has_all_companies
                details = f"- Comparison length: {len(comparison)}, Sources: {sources_used}, Companies: {len(companies)}"
                return self.log_test("Company Comparison", overall_success, details)
            else:
                return self.log_test("Company Comparison", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Company Comparison", False, f"- Error: {str(e)}")

    def test_vector_retrieval_quality(self) -> bool:
        """Test quality of vector retrieval"""
        try:
            # Test with a specific technical query
            query = "artificial intelligence machine learning"
            payload = {"query": query, "max_results": 3}
            
            print(f"🎯 Testing vector retrieval quality: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                sources = data.get('sources', [])
                
                # Check similarity scores
                similarities = [source.get('similarity', 0) for source in sources]
                avg_similarity = sum(similarities) / len(similarities) if similarities else 0
                
                # Check if similarities are reasonable (> 0.1 threshold from code)
                good_similarities = all(sim > 0.1 for sim in similarities)
                reasonable_avg = avg_similarity > 0.15
                
                overall_success = good_similarities and reasonable_avg and len(sources) > 0
                details = f"- Avg similarity: {avg_similarity:.3f}, Min similarity: {min(similarities) if similarities else 0:.3f}"
                return self.log_test("Vector Retrieval Quality", overall_success, details)
            else:
                return self.log_test("Vector Retrieval Quality", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Vector Retrieval Quality", False, f"- Error: {str(e)}")

    def test_llm_response_generation(self) -> bool:
        """Test LLM response generation quality"""
        try:
            query = "What makes Terracom SA different from other companies?"
            payload = {"query": query, "max_results": 5}
            
            print(f"🤖 Testing LLM response generation: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '')
                
                # Check response quality indicators
                has_good_length = 100 < len(answer) < 2000  # Reasonable length
                mentions_terracom = 'terracom' in answer.lower()
                has_structure = any(indicator in answer.lower() for indicator in ['however', 'additionally', 'furthermore', 'moreover', 'specifically'])
                
                overall_success = has_good_length and mentions_terracom
                details = f"- Length: {len(answer)}, Mentions Terracom: {mentions_terracom}, Structured: {has_structure}"
                return self.log_test("LLM Response Generation", overall_success, details)
            else:
                return self.log_test("LLM Response Generation", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("LLM Response Generation", False, f"- Error: {str(e)}")

    def test_error_handling(self) -> bool:
        """Test API error handling"""
        try:
            # Test with empty query
            payload = {"query": "", "max_results": 5}
            
            print("🚫 Testing error handling with empty query")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=10)
            
            # Should either handle gracefully (200) or return appropriate error
            handles_gracefully = response.status_code in [200, 400, 422]
            
            if response.status_code == 200:
                data = response.json()
                answer = data.get('answer', '')
                # Should provide some kind of response even for empty query
                has_response = len(answer) > 0
                success = has_response
                details = f"- Handled gracefully with response length: {len(answer)}"
            else:
                success = True  # Appropriate error response
                details = f"- Returned appropriate error: {response.status_code}"
            
            return self.log_test("Error Handling", success, details)
                
        except Exception as e:
            return self.log_test("Error Handling", False, f"- Error: {str(e)}")

    # HIGH PRIORITY FAILING TEST CASES (Recently Fixed)
    def test_qrpatrol_checkpoint_types(self) -> bool:
        """Test QRPatrol checkpoint types query - HIGH PRIORITY"""
        try:
            query = "Which checkpoint types does QR-Patrol support?"
            payload = {"query": query, "max_results": 5}
            
            print(f"🎯 Testing QRPatrol Checkpoint Types: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should return "QR codes, NFC tags, Beacons, Virtual checkpoints"
                expected_types = ['qr codes', 'nfc tags', 'beacons', 'virtual checkpoints']
                found_types = [t for t in expected_types if t in answer]
                
                # Must find all 4 checkpoint types
                all_types_found = len(found_types) == 4
                
                details = f"- Found types: {found_types} ({len(found_types)}/4)"
                return self.log_test("QRPatrol Checkpoint Types", all_types_found, details)
            else:
                return self.log_test("QRPatrol Checkpoint Types", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("QRPatrol Checkpoint Types", False, f"- Error: {str(e)}")

    def test_qrpatrol_pricing_queries(self) -> bool:
        """Test QRPatrol pricing queries - HIGH PRIORITY"""
        try:
            query = "QR-Patrol pricing: Starting from per guard/month"
            payload = {"query": query, "max_results": 5}
            
            print(f"🎯 Testing QRPatrol Pricing: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '')
                
                # Expected: Should return Base $2.46, Pro $4.91, Gold $9.25 USD pricing
                expected_prices = ['2.46', '4.91', '9.25']
                found_prices = [p for p in expected_prices if p in answer]
                
                # Should mention Base, Pro, Gold plans
                plan_types = ['base', 'pro', 'gold']
                found_plans = [p for p in plan_types if p.lower() in answer.lower()]
                
                has_all_prices = len(found_prices) == 3
                has_all_plans = len(found_plans) == 3
                
                overall_success = has_all_prices and has_all_plans
                details = f"- Prices: {found_prices}, Plans: {found_plans}"
                return self.log_test("QRPatrol Pricing Queries", overall_success, details)
            else:
                return self.log_test("QRPatrol Pricing Queries", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("QRPatrol Pricing Queries", False, f"- Error: {str(e)}")

    def test_qrpatrol_annual_discounts(self) -> bool:
        """Test QRPatrol annual discount percentages - HIGH PRIORITY"""
        try:
            query = "QR-Patrol pricelist: annual discount percentages by tier"
            payload = {"query": query, "max_results": 5}
            
            print(f"🎯 Testing QRPatrol Annual Discounts: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '')
                
                # Expected: Should return "Base Plan 15%, Pro Plan 15%, Gold Plan 20%"
                expected_discounts = ['15%', '20%']
                found_discounts = [d for d in expected_discounts if d in answer]
                
                # Should mention Base and Pro 15%, Gold 20%
                has_base_pro_15 = 'base' in answer.lower() and 'pro' in answer.lower() and '15%' in answer
                has_gold_20 = 'gold' in answer.lower() and '20%' in answer
                
                overall_success = has_base_pro_15 and has_gold_20
                details = f"- Found discounts: {found_discounts}, Base/Pro 15%: {has_base_pro_15}, Gold 20%: {has_gold_20}"
                return self.log_test("QRPatrol Annual Discounts", overall_success, details)
            else:
                return self.log_test("QRPatrol Annual Discounts", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("QRPatrol Annual Discounts", False, f"- Error: {str(e)}")

    def test_guard_patrol_actions(self) -> bool:
        """Test Guard patrol actions query - HIGH PRIORITY"""
        try:
            query = "Give two actions from Perform a patrol as a Guard (mobile)"
            payload = {"query": query, "max_results": 5}
            
            print(f"🎯 Testing Guard Patrol Actions: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention specific patrol steps like Start patrol, scan checkpoint, send Incident/MME, SOS, End patrol
                expected_actions = ['start patrol', 'scan checkpoint', 'incident', 'sos', 'end patrol']
                found_actions = [a for a in expected_actions if a in answer]
                
                # Should find at least 2 actions as requested
                has_sufficient_actions = len(found_actions) >= 2
                
                details = f"- Found actions: {found_actions} ({len(found_actions)}/5 possible)"
                return self.log_test("Guard Patrol Actions", has_sufficient_actions, details)
            else:
                return self.log_test("Guard Patrol Actions", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Guard Patrol Actions", False, f"- Error: {str(e)}")

    def test_qrpatrol_user_guides(self) -> bool:
        """Test QRPatrol User Guides location - HIGH PRIORITY"""
        try:
            query = "Where do I find QR-Patrol User Guides?"
            payload = {"query": query, "max_results": 5}
            
            print(f"🎯 Testing QRPatrol User Guides: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention learning.qrpatrol.com and PDFs
                expected_elements = ['learning.qrpatrol.com', 'pdf']
                found_elements = [e for e in expected_elements if e in answer]
                
                # Should mention both learning center and PDFs
                has_learning_center = 'learning.qrpatrol.com' in answer
                has_pdf_mention = 'pdf' in answer
                
                overall_success = has_learning_center and has_pdf_mention
                details = f"- Learning center: {has_learning_center}, PDF mention: {has_pdf_mention}"
                return self.log_test("QRPatrol User Guides", overall_success, details)
            else:
                return self.log_test("QRPatrol User Guides", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("QRPatrol User Guides", False, f"- Error: {str(e)}")

    def test_workeen_ai_pricing(self) -> bool:
        """Test Workeen AI pricing query - HIGH PRIORITY"""
        try:
            query = "Workeen AI pricing per employee per month"
            payload = {"query": query, "max_results": 5}
            
            print(f"🎯 Testing Workeen AI Pricing: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '')
                
                # Expected: Should return $2 per employee per month (billed yearly)
                has_price_2 = '$2' in answer
                has_per_employee = 'per employee' in answer.lower()
                has_per_month = 'per month' in answer.lower()
                has_yearly_billing = 'yearly' in answer.lower() or 'annual' in answer.lower()
                
                overall_success = has_price_2 and has_per_employee and has_per_month
                details = f"- $2: {has_price_2}, per employee: {has_per_employee}, per month: {has_per_month}, yearly: {has_yearly_billing}"
                return self.log_test("Workeen AI Pricing", overall_success, details)
            else:
                return self.log_test("Workeen AI Pricing", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen AI Pricing", False, f"- Error: {str(e)}")

    def test_face_verification_training(self) -> bool:
        """Test Face Verification training photos query - HIGH PRIORITY"""
        try:
            query = "Face Verification training: how many photos per guard?"
            payload = {"query": query, "max_results": 5}
            
            print(f"🎯 Testing Face Verification Training: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should return "up to 4 photos"
                has_4_photos = '4 photos' in answer or 'up to 4' in answer
                has_face_verification = 'face verification' in answer
                
                overall_success = has_4_photos and has_face_verification
                details = f"- 4 photos: {has_4_photos}, Face verification: {has_face_verification}"
                return self.log_test("Face Verification Training", overall_success, details)
            else:
                return self.log_test("Face Verification Training", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Face Verification Training", False, f"- Error: {str(e)}")

    def test_azure_ad_login(self) -> bool:
        """Test Azure AD login option query - HIGH PRIORITY"""
        try:
            query = "Azure AD/Entra login option for QR-Patrol web app?"
            payload = {"query": query, "max_results": 5}
            
            print(f"🎯 Testing Azure AD Login: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention support when enabled + Microsoft sign-in
                has_azure_support = 'azure' in answer or 'entra' in answer
                has_microsoft_signin = 'microsoft' in answer and 'sign' in answer
                has_enabled_mention = 'enabled' in answer or 'administrator' in answer
                
                overall_success = has_azure_support and (has_microsoft_signin or has_enabled_mention)
                details = f"- Azure/Entra: {has_azure_support}, Microsoft sign-in: {has_microsoft_signin}, Enabled: {has_enabled_mention}"
                return self.log_test("Azure AD Login", overall_success, details)
            else:
                return self.log_test("Azure AD Login", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Azure AD Login", False, f"- Error: {str(e)}")

    def test_qrpatrol_pattern_variations(self) -> bool:
        """Test various QR-Patrol pattern variations"""
        try:
            patterns = ["qr-patrol", "qr patrol", "qrpatrol"]
            all_success = True
            details_list = []
            
            for pattern in patterns:
                query = f"What is {pattern}?"
                payload = {"query": query, "max_results": 3}
                
                print(f"🔄 Testing pattern variation: '{pattern}'")
                response = requests.post(f"{self.api_url}/query", json=payload, timeout=20)
                
                if response.status_code == 200:
                    data = response.json()
                    answer = data.get('answer', '').lower()
                    
                    # Should recognize all variations and provide QR-Patrol info
                    mentions_qrpatrol = any(p in answer for p in ['qrpatrol', 'qr patrol', 'qr-patrol'])
                    mentions_security = 'security' in answer or 'patrol' in answer or 'guard' in answer
                    
                    pattern_success = mentions_qrpatrol and mentions_security
                    details_list.append(f"{pattern}: {pattern_success}")
                    
                    if not pattern_success:
                        all_success = False
                else:
                    all_success = False
                    details_list.append(f"{pattern}: HTTP {response.status_code}")
            
            details = f"- Patterns: {', '.join(details_list)}"
            return self.log_test("QRPatrol Pattern Variations", all_success, details)
                
        except Exception as e:
            return self.log_test("QRPatrol Pattern Variations", False, f"- Error: {str(e)}")

    def test_pricing_edge_cases(self) -> bool:
        """Test edge cases for pricing queries"""
        try:
            edge_queries = [
                "How much does QR-Patrol cost?",
                "Workeen pricing information",
                "QRPatrol Gold plan price"
            ]
            
            successful_queries = 0
            total_queries = len(edge_queries)
            
            for query in edge_queries:
                payload = {"query": query, "max_results": 3}
                
                print(f"💰 Testing pricing edge case: '{query}'")
                response = requests.post(f"{self.api_url}/query", json=payload, timeout=20)
                
                if response.status_code == 200:
                    data = response.json()
                    answer = data.get('answer', '').lower()
                    
                    # Should provide pricing information
                    has_pricing = any(indicator in answer for indicator in ['$', 'usd', 'price', 'cost', 'per month', 'per employee'])
                    
                    if has_pricing:
                        successful_queries += 1
            
            success_rate = successful_queries / total_queries
            overall_success = success_rate >= 0.67  # At least 2/3 should work
            
            details = f"- Success rate: {successful_queries}/{total_queries} ({success_rate:.1%})"
            return self.log_test("Pricing Edge Cases", overall_success, details)
                
        except Exception as e:
            return self.log_test("Pricing Edge Cases", False, f"- Error: {str(e)}")

    # WORKEEN AI PDF CONTENT INTEGRATION TESTS (21 specific questions)
    def test_workeen_signin_location(self) -> bool:
        """Test Q1: Where do I sign in to Workeen?"""
        try:
            query = "Where do I sign in to Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Sign-in Location: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '')
                
                # Expected: Should return https://app.workeen.ai
                has_correct_url = 'https://app.workeen.ai' in answer
                
                details = f"- Contains correct URL: {has_correct_url}"
                return self.log_test("Workeen Sign-in Location", has_correct_url, details)
            else:
                return self.log_test("Workeen Sign-in Location", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Sign-in Location", False, f"- Error: {str(e)}")

    def test_workeen_first_login(self) -> bool:
        """Test Q2: What do I do on first login to Workeen?"""
        try:
            query = "What do I do on first login to Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen First Login: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention provided password + change via Company → Users
                has_provided_password = 'provided password' in answer
                has_company_users = 'company' in answer and 'users' in answer
                
                overall_success = has_provided_password and has_company_users
                details = f"- Provided password: {has_provided_password}, Company→Users: {has_company_users}"
                return self.log_test("Workeen First Login", overall_success, details)
            else:
                return self.log_test("Workeen First Login", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen First Login", False, f"- Error: {str(e)}")

    def test_workeen_password_reset(self) -> bool:
        """Test Q3: How do I reset a forgotten password in Workeen?"""
        try:
            query = "How do I reset a forgotten password in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Password Reset: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '')
                
                # Expected: Should mention "Forgot your password? Click here"
                has_forgot_password_link = 'forgot your password' in answer.lower() and 'click here' in answer.lower()
                
                details = f"- Contains forgot password link: {has_forgot_password_link}"
                return self.log_test("Workeen Password Reset", has_forgot_password_link, details)
            else:
                return self.log_test("Workeen Password Reset", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Password Reset", False, f"- Error: {str(e)}")

    def test_workeen_timezone_setting(self) -> bool:
        """Test Q4: How do I set the time zone in Workeen?"""
        try:
            query = "How do I set the time zone in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Timezone Setting: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention User Profile → Settings → Time Zone
                has_user_profile = 'user profile' in answer
                has_settings = 'settings' in answer
                has_time_zone = 'time zone' in answer
                
                overall_success = has_user_profile and has_settings and has_time_zone
                details = f"- User Profile: {has_user_profile}, Settings: {has_settings}, Time Zone: {has_time_zone}"
                return self.log_test("Workeen Timezone Setting", overall_success, details)
            else:
                return self.log_test("Workeen Timezone Setting", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Timezone Setting", False, f"- Error: {str(e)}")

    def test_workeen_company_details(self) -> bool:
        """Test Q5: Where do I enter company details in Workeen?"""
        try:
            query = "Where do I enter company details in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Company Details: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention Company → Company
                has_company_menu = 'company' in answer and ('→' in answer or 'menu' in answer)
                
                details = f"- Contains Company menu reference: {has_company_menu}"
                return self.log_test("Workeen Company Details", has_company_menu, details)
            else:
                return self.log_test("Workeen Company Details", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Company Details", False, f"- Error: {str(e)}")

    def test_workeen_department_requirement(self) -> bool:
        """Test Q6: Why must I create at least one department in Workeen?"""
        try:
            query = "Why must I create at least one department in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Department Requirement: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention Main/Central department limitations
                has_main_central = 'main' in answer or 'central' in answer
                has_limitations = 'can\'t hold employees' in answer or 'scheduling happens' in answer or 'lowest-level' in answer
                
                overall_success = has_main_central and has_limitations
                details = f"- Main/Central: {has_main_central}, Limitations: {has_limitations}"
                return self.log_test("Workeen Department Requirement", overall_success, details)
            else:
                return self.log_test("Workeen Department Requirement", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Department Requirement", False, f"- Error: {str(e)}")

    def test_workeen_department_settings(self) -> bool:
        """Test Q7: What department settings matter for scheduling in Workeen?"""
        try:
            query = "What department settings matter for scheduling in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Department Settings: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention Template Duration
                has_template_duration = 'template duration' in answer
                
                details = f"- Contains Template Duration: {has_template_duration}"
                return self.log_test("Workeen Department Settings", has_template_duration, details)
            else:
                return self.log_test("Workeen Department Settings", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Department Settings", False, f"- Error: {str(e)}")

    def test_workeen_department_move(self) -> bool:
        """Test Q8: Can I move a department in Workeen?"""
        try:
            query = "Can I move a department in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Department Move: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention restrictions
                has_restrictions = 'can\'t move' in answer or 'cannot move' in answer or 'restrictions' in answer
                
                details = f"- Contains restrictions: {has_restrictions}"
                return self.log_test("Workeen Department Move", has_restrictions, details)
            else:
                return self.log_test("Workeen Department Move", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Department Move", False, f"- Error: {str(e)}")

    def test_workeen_user_roles(self) -> bool:
        """Test Q9: What user roles exist in Workeen?"""
        try:
            query = "What user roles exist in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen User Roles: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should return Global Admin, Division Admin, Manager
                has_global_admin = 'global admin' in answer
                has_division_admin = 'division admin' in answer
                has_manager = 'manager' in answer
                
                overall_success = has_global_admin and has_division_admin and has_manager
                details = f"- Global Admin: {has_global_admin}, Division Admin: {has_division_admin}, Manager: {has_manager}"
                return self.log_test("Workeen User Roles", overall_success, details)
            else:
                return self.log_test("Workeen User Roles", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen User Roles", False, f"- Error: {str(e)}")

    def test_workeen_global_admin_capabilities(self) -> bool:
        """Test Q10: What can a Global Admin do in Workeen?"""
        try:
            query = "What can a Global Admin do in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Global Admin Capabilities: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention global data management, billing
                has_global_data = 'global data' in answer
                has_billing = 'billing' in answer
                
                overall_success = has_global_data and has_billing
                details = f"- Global data: {has_global_data}, Billing: {has_billing}"
                return self.log_test("Workeen Global Admin Capabilities", overall_success, details)
            else:
                return self.log_test("Workeen Global Admin Capabilities", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Global Admin Capabilities", False, f"- Error: {str(e)}")

    def test_workeen_division_admin_permissions(self) -> bool:
        """Test Q11: Can Division Admins create other admins in Workeen?"""
        try:
            query = "Can Division Admins create other admins in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Division Admin Permissions: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention within department permissions
                has_department_permissions = 'within' in answer and 'department' in answer
                has_create_admins = 'create' in answer and ('admin' in answer or 'manager' in answer)
                
                overall_success = has_department_permissions or has_create_admins
                details = f"- Department permissions: {has_department_permissions}, Create admins: {has_create_admins}"
                return self.log_test("Workeen Division Admin Permissions", overall_success, details)
            else:
                return self.log_test("Workeen Division Admin Permissions", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Division Admin Permissions", False, f"- Error: {str(e)}")

    def test_workeen_password_complexity(self) -> bool:
        """Test Q12: What's the password complexity rule in Workeen?"""
        try:
            query = "What's the password complexity rule in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Password Complexity: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention 8-20 chars with requirements
                has_8_20_chars = '8' in answer and '20' in answer and 'char' in answer
                has_requirements = 'lowercase' in answer and 'uppercase' in answer and 'number' in answer
                
                overall_success = has_8_20_chars and has_requirements
                details = f"- 8-20 chars: {has_8_20_chars}, Requirements: {has_requirements}"
                return self.log_test("Workeen Password Complexity", overall_success, details)
            else:
                return self.log_test("Workeen Password Complexity", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Password Complexity", False, f"- Error: {str(e)}")

    def test_workeen_skills_mandatory(self) -> bool:
        """Test Q13: Are categories/skills mandatory in Workeen?"""
        try:
            query = "Are categories/skills mandatory in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Skills Mandatory: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention optional but helpful
                has_optional = 'optional' in answer
                has_helpful = 'helpful' in answer or 'better' in answer or 'support' in answer
                
                overall_success = has_optional and has_helpful
                details = f"- Optional: {has_optional}, Helpful: {has_helpful}"
                return self.log_test("Workeen Skills Mandatory", overall_success, details)
            else:
                return self.log_test("Workeen Skills Mandatory", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Skills Mandatory", False, f"- Error: {str(e)}")

    def test_workeen_skills_modeling(self) -> bool:
        """Test Q14: How are skills modeled in Workeen?"""
        try:
            query = "How are skills modeled in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Skills Modeling: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention Skill Types, levels 1-5
                has_skill_types = 'skill types' in answer
                has_levels = 'level' in answer and ('1' in answer and '5' in answer)
                
                overall_success = has_skill_types and has_levels
                details = f"- Skill Types: {has_skill_types}, Levels 1-5: {has_levels}"
                return self.log_test("Workeen Skills Modeling", overall_success, details)
            else:
                return self.log_test("Workeen Skills Modeling", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Skills Modeling", False, f"- Error: {str(e)}")

    def test_workeen_mandatory_vs_desired_skills(self) -> bool:
        """Test Q15: What's the difference between Mandatory vs Desired skills in Workeen?"""
        try:
            query = "What's the difference between Mandatory vs Desired skills in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Mandatory vs Desired Skills: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should explain assignment rules
                has_mandatory_rules = 'mandatory' in answer and ('must' in answer or 'assign' in answer)
                has_desired_rules = 'desired' in answer and ('coverage' in answer or 'ranking' in answer or 'score' in answer)
                
                overall_success = has_mandatory_rules and has_desired_rules
                details = f"- Mandatory rules: {has_mandatory_rules}, Desired rules: {has_desired_rules}"
                return self.log_test("Workeen Mandatory vs Desired Skills", overall_success, details)
            else:
                return self.log_test("Workeen Mandatory vs Desired Skills", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Mandatory vs Desired Skills", False, f"- Error: {str(e)}")

    def test_workeen_employment_rules(self) -> bool:
        """Test Q16: What are Employment Rules for in Workeen?"""
        try:
            query = "What are Employment Rules for in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Employment Rules: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention labor-law compliance
                has_labor_law = 'labor' in answer and 'law' in answer
                has_compliance = 'compliance' in answer
                
                overall_success = has_labor_law or has_compliance
                details = f"- Labor law: {has_labor_law}, Compliance: {has_compliance}"
                return self.log_test("Workeen Employment Rules", overall_success, details)
            else:
                return self.log_test("Workeen Employment Rules", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Employment Rules", False, f"- Error: {str(e)}")

    def test_workeen_add_employees_location(self) -> bool:
        """Test Q17: Where can I add employees in Workeen?"""
        try:
            query = "Where can I add employees in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Add Employees Location: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention Employees page, lowest-level departments
                has_employees_page = 'employees page' in answer
                has_lowest_level = 'lowest-level' in answer or 'lowest level' in answer
                
                overall_success = has_employees_page and has_lowest_level
                details = f"- Employees page: {has_employees_page}, Lowest-level: {has_lowest_level}"
                return self.log_test("Workeen Add Employees Location", overall_success, details)
            else:
                return self.log_test("Workeen Add Employees Location", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Add Employees Location", False, f"- Error: {str(e)}")

    def test_workeen_employee_fields(self) -> bool:
        """Test Q18: What fields can I set for an employee in Workeen?"""
        try:
            query = "What fields can I set for an employee in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Employee Fields: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention details, contacts, category
                has_details = 'details' in answer
                has_contacts = 'contacts' in answer
                has_category = 'category' in answer
                
                overall_success = has_details and has_contacts and has_category
                details = f"- Details: {has_details}, Contacts: {has_contacts}, Category: {has_category}"
                return self.log_test("Workeen Employee Fields", overall_success, details)
            else:
                return self.log_test("Workeen Employee Fields", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Employee Fields", False, f"- Error: {str(e)}")

    def test_workeen_employee_group_types(self) -> bool:
        """Test Q19: What types of Employee Groups exist in Workeen?"""
        try:
            query = "What types of Employee Groups exist in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Employee Group Types: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention Collaboration types
                has_collaboration = 'collaboration' in answer
                has_no_collaboration = 'no collaboration' in answer
                has_custom = 'custom' in answer
                
                overall_success = has_collaboration and (has_no_collaboration or has_custom)
                details = f"- Collaboration: {has_collaboration}, No Collaboration: {has_no_collaboration}, Custom: {has_custom}"
                return self.log_test("Workeen Employee Group Types", overall_success, details)
            else:
                return self.log_test("Workeen Employee Group Types", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Employee Group Types", False, f"- Error: {str(e)}")

    def test_workeen_spots_definition(self) -> bool:
        """Test Q20: What are Spots in Workeen?"""
        try:
            query = "What are Spots in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Spots Definition: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention specific places, Spot Skills
                has_specific_places = 'specific places' in answer
                has_spot_skills = 'spot skills' in answer
                
                overall_success = has_specific_places and has_spot_skills
                details = f"- Specific places: {has_specific_places}, Spot Skills: {has_spot_skills}"
                return self.log_test("Workeen Spots Definition", overall_success, details)
            else:
                return self.log_test("Workeen Spots Definition", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Spots Definition", False, f"- Error: {str(e)}")

    def test_workeen_delete_spot_location(self) -> bool:
        """Test Q21: Can I delete a Spot or Location in Workeen?"""
        try:
            query = "Can I delete a Spot or Location in Workeen?"
            payload = {"query": query, "max_results": 5}
            
            print(f"📋 Testing Workeen Delete Spot/Location: '{query}'")
            response = requests.post(f"{self.api_url}/query", json=payload, timeout=30)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                answer = data.get('answer', '').lower()
                
                # Expected: Should mention linking restrictions
                has_restrictions = 'cannot delete' in answer or 'can\'t delete' in answer or 'restrictions' in answer
                has_linking = 'linked' in answer or 'linking' in answer
                
                overall_success = has_restrictions and has_linking
                details = f"- Restrictions: {has_restrictions}, Linking: {has_linking}"
                return self.log_test("Workeen Delete Spot/Location", overall_success, details)
            else:
                return self.log_test("Workeen Delete Spot/Location", False, f"- Status: {response.status_code}")
                
        except Exception as e:
            return self.log_test("Workeen Delete Spot/Location", False, f"- Error: {str(e)}")

    def run_all_tests(self) -> Dict[str, Any]:
        """Run all backend tests"""
        print("🚀 Starting RAG Assistant Backend Testing")
        print("=" * 60)
        
        start_time = time.time()
        
        # Basic API tests
        print("\n📡 Testing Basic API Endpoints...")
        self.test_health_check()
        self.test_stats_endpoint()
        
        # Scraping tests
        print("\n🕷️  Testing Web Scraping...")
        scrape_success = self.test_scrape_endpoint()
        
        # Wait a moment for indexing to complete
        if scrape_success:
            print("⏳ Waiting for vector indexing to complete...")
            time.sleep(5)
        
        self.test_scraped_content_endpoint()
        
        # HIGH PRIORITY FAILING TEST CASES (Recently Fixed)
        print("\n🎯 Testing HIGH PRIORITY Recently Fixed Test Cases...")
        self.test_qrpatrol_checkpoint_types()
        self.test_qrpatrol_pricing_queries()
        self.test_qrpatrol_annual_discounts()
        self.test_guard_patrol_actions()
        self.test_qrpatrol_user_guides()
        self.test_workeen_ai_pricing()
        self.test_face_verification_training()
        self.test_azure_ad_login()
        
        # WORKEEN AI PDF CONTENT INTEGRATION TESTS (21 specific questions)
        print("\n📋 Testing Workeen AI PDF Content Integration (21 Questions)...")
        print("   Sign-in & First Steps (Q1-Q4):")
        self.test_workeen_signin_location()
        self.test_workeen_first_login()
        self.test_workeen_password_reset()
        self.test_workeen_timezone_setting()
        
        print("   Account & Company Structure (Q5-Q8):")
        self.test_workeen_company_details()
        self.test_workeen_department_requirement()
        self.test_workeen_department_settings()
        self.test_workeen_department_move()
        
        print("   Users & Roles (Q9-Q12):")
        self.test_workeen_user_roles()
        self.test_workeen_global_admin_capabilities()
        self.test_workeen_division_admin_permissions()
        self.test_workeen_password_complexity()
        
        print("   Skills & Employment (Q13-Q16):")
        self.test_workeen_skills_mandatory()
        self.test_workeen_skills_modeling()
        self.test_workeen_mandatory_vs_desired_skills()
        self.test_workeen_employment_rules()
        
        print("   Employees & Groups (Q17-Q19):")
        self.test_workeen_add_employees_location()
        self.test_workeen_employee_fields()
        self.test_workeen_employee_group_types()
        
        print("   Clients, Locations, Spots (Q20-Q21):")
        self.test_workeen_spots_definition()
        self.test_workeen_delete_spot_location()
        
        # Pattern variations and edge cases
        print("\n🔄 Testing Pattern Variations and Edge Cases...")
        self.test_qrpatrol_pattern_variations()
        self.test_pricing_edge_cases()
        
        # RAG functionality tests
        print("\n🧠 Testing RAG Functionality...")
        self.test_rag_query_basic()
        self.test_rag_query_workeen()
        self.test_rag_query_qrpatrol()
        self.test_company_comparison()
        
        # Advanced tests
        print("\n🎯 Testing Advanced Features...")
        self.test_vector_retrieval_quality()
        self.test_llm_response_generation()
        self.test_error_handling()
        
        # Final stats check
        print("\n📊 Final System Check...")
        self.test_stats_endpoint()
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Results summary
        print("\n" + "=" * 60)
        print("📋 TEST RESULTS SUMMARY")
        print("=" * 60)
        print(f"Tests Run: {self.tests_run}")
        print(f"Tests Passed: {self.tests_passed}")
        print(f"Tests Failed: {self.tests_run - self.tests_passed}")
        print(f"Success Rate: {(self.tests_passed/self.tests_run)*100:.1f}%")
        print(f"Duration: {duration:.1f} seconds")
        
        if self.tests_passed == self.tests_run:
            print("🎉 ALL TESTS PASSED! RAG Assistant is working correctly.")
            return {"status": "success", "passed": self.tests_passed, "total": self.tests_run}
        else:
            failed = self.tests_run - self.tests_passed
            print(f"⚠️  {failed} TEST(S) FAILED. Please check the issues above.")
            return {"status": "partial", "passed": self.tests_passed, "total": self.tests_run, "failed": failed}

def main():
    """Main test execution"""
    print("RAG Assistant Backend Testing Suite")
    print("Testing against: https://smart-terracom.preview.emergentagent.com")
    
    tester = RAGAssistantTester()
    results = tester.run_all_tests()
    
    # Return appropriate exit code
    if results["status"] == "success":
        return 0
    else:
        return 1

if __name__ == "__main__":
    sys.exit(main())