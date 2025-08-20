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