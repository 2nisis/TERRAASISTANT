#!/usr/bin/env python3
"""
Terminal RAG Assistant for Terracom SA, Workeen.ai, and QRPatrol
Enterprise-level RAG system with command-line interface
"""

import asyncio
import aiohttp
import json
import sys
import os
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any

# Terminal colors
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

class TerminalRAGAssistant:
    def __init__(self, backend_url: str = "http://localhost:8001"):
        self.backend_url = backend_url
        self.api_url = f"{backend_url}/api"
        self.session = None
        
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    def print_header(self):
        """Print application header"""
        print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*70}")
        print("🤖 TERRACOM ENTERPRISE RAG ASSISTANT")
        print("    Intelligent Information Retrieval System")
        print("    Companies: Terracom SA | Workeen.ai | QRPatrol")
        print(f"{'='*70}{Colors.ENDC}\n")
    
    def print_menu(self):
        """Print main menu"""
        print(f"{Colors.CYAN}{Colors.BOLD}Available Commands:{Colors.ENDC}")
        print(f"{Colors.GREEN}1. scrape    {Colors.ENDC}- Scrape content from company websites")
        print(f"{Colors.GREEN}2. query     {Colors.ENDC}- Ask questions about the companies")
        print(f"{Colors.GREEN}3. compare   {Colors.ENDC}- Compare companies on specific criteria")
        print(f"{Colors.GREEN}4. stats     {Colors.ENDC}- View system statistics")
        print(f"{Colors.GREEN}5. content   {Colors.ENDC}- View scraped content summary")
        print(f"{Colors.GREEN}6. help      {Colors.ENDC}- Show detailed help")
        print(f"{Colors.GREEN}7. quit      {Colors.ENDC}- Exit the assistant")
        print()
    
    async def scrape_websites(self):
        """Trigger website scraping"""
        print(f"{Colors.WARNING}🕷️  Scraping company websites...{Colors.ENDC}")
        
        try:
            async with self.session.post(f"{self.api_url}/scrape") as response:
                if response.status == 200:
                    data = await response.json()
                    print(f"{Colors.GREEN}✅ Scraping completed successfully!{Colors.ENDC}")
                    print(f"📊 Scraped {len(data.get('scraped_sites', []))} websites:")
                    
                    for site in data.get('scraped_sites', []):
                        print(f"   • {Colors.BLUE}{site['company']}{Colors.ENDC}: {site['url']}")
                else:
                    print(f"{Colors.FAIL}❌ Scraping failed: {response.status}{Colors.ENDC}")
                    
        except Exception as e:
            print(f"{Colors.FAIL}❌ Error during scraping: {str(e)}{Colors.ENDC}")
    
    async def query_rag(self, query: str = None):
        """Process RAG query"""
        if not query:
            print(f"{Colors.CYAN}💬 Enter your question about Terracom SA, Workeen.ai, or QRPatrol:{Colors.ENDC}")
            query = input(f"{Colors.BOLD}Question: {Colors.ENDC}").strip()
        
        if not query:
            print(f"{Colors.WARNING}⚠️  No query provided{Colors.ENDC}")
            return
        
        print(f"\n{Colors.WARNING}🔍 Processing query: {Colors.BOLD}{query}{Colors.ENDC}")
        
        try:
            payload = {"query": query, "max_results": 5}
            async with self.session.post(f"{self.api_url}/query", json=payload) as response:
                if response.status == 200:
                    data = await response.json()
                    self.display_rag_response(data)
                else:
                    error_text = await response.text()
                    print(f"{Colors.FAIL}❌ Query failed: {response.status} - {error_text}{Colors.ENDC}")
                    
        except Exception as e:
            print(f"{Colors.FAIL}❌ Error processing query: {str(e)}{Colors.ENDC}")
    
    def display_rag_response(self, data: Dict[str, Any]):
        """Display RAG response in formatted way"""
        print(f"\n{Colors.GREEN}{Colors.BOLD}🎯 ANSWER:{Colors.ENDC}")
        print(f"{Colors.CYAN}{'─'*60}{Colors.ENDC}")
        
        # Format and display answer
        answer = data.get('answer', 'No answer provided')
        print(f"{answer}\n")
        
        # Display sources
        sources = data.get('sources', [])
        if sources:
            print(f"{Colors.BLUE}{Colors.BOLD}📚 SOURCES USED ({len(sources)}):{Colors.ENDC}")
            print(f"{Colors.CYAN}{'─'*60}{Colors.ENDC}")
            
            for i, source in enumerate(sources, 1):
                similarity = source.get('similarity', 0)
                company = source.get('company', 'Unknown')
                url = source.get('url', 'No URL')
                
                print(f"{Colors.GREEN}{i}. {company}{Colors.ENDC}")
                print(f"   📎 {url}")
                print(f"   🎯 Relevance: {similarity:.2%}\n")
        
        print(f"{Colors.CYAN}{'─'*60}{Colors.ENDC}")
    
    async def compare_companies(self, criteria: str = None):
        """Compare companies on specific criteria"""
        if not criteria:
            print(f"{Colors.CYAN}⚖️  Enter comparison criteria:{Colors.ENDC}")
            print("Examples: 'services offered', 'target market', 'technology stack', 'pricing'")
            criteria = input(f"{Colors.BOLD}Criteria: {Colors.ENDC}").strip()
        
        if not criteria:
            print(f"{Colors.WARNING}⚠️  No criteria provided{Colors.ENDC}")
            return
        
        print(f"\n{Colors.WARNING}⚖️  Comparing companies on: {Colors.BOLD}{criteria}{Colors.ENDC}")
        
        try:
            payload = {"criteria": criteria}
            async with self.session.post(f"{self.api_url}/compare", json=payload) as response:
                if response.status == 200:
                    data = await response.json()
                    self.display_comparison(data)
                else:
                    error_text = await response.text()
                    print(f"{Colors.FAIL}❌ Comparison failed: {response.status} - {error_text}{Colors.ENDC}")
                    
        except Exception as e:
            print(f"{Colors.FAIL}❌ Error during comparison: {str(e)}{Colors.ENDC}")
    
    def display_comparison(self, data: Dict[str, Any]):
        """Display comparison results"""
        print(f"\n{Colors.GREEN}{Colors.BOLD}⚖️  COMPARISON RESULTS:{Colors.ENDC}")
        print(f"{Colors.CYAN}{'─'*60}{Colors.ENDC}")
        print(f"{Colors.BLUE}Criteria: {Colors.BOLD}{data.get('criteria', 'N/A')}{Colors.ENDC}")
        print(f"{Colors.BLUE}Companies: {', '.join(data.get('companies', []))}{Colors.ENDC}")
        print(f"{Colors.CYAN}{'─'*60}{Colors.ENDC}")
        
        comparison = data.get('comparison', 'No comparison available')
        print(f"{comparison}\n")
        
        sources_used = data.get('sources_used', 0)
        print(f"{Colors.GREEN}📊 Analysis based on {sources_used} information sources{Colors.ENDC}")
        print(f"{Colors.CYAN}{'─'*60}{Colors.ENDC}")
    
    async def get_stats(self):
        """Get and display system statistics"""
        try:
            async with self.session.get(f"{self.api_url}/stats") as response:
                if response.status == 200:
                    data = await response.json()
                    self.display_stats(data)
                else:
                    print(f"{Colors.FAIL}❌ Failed to get stats: {response.status}{Colors.ENDC}")
                    
        except Exception as e:
            print(f"{Colors.FAIL}❌ Error getting stats: {str(e)}{Colors.ENDC}")
    
    def display_stats(self, data: Dict[str, Any]):
        """Display system statistics"""
        print(f"\n{Colors.GREEN}{Colors.BOLD}📊 SYSTEM STATISTICS:{Colors.ENDC}")
        print(f"{Colors.CYAN}{'─'*40}{Colors.ENDC}")
        print(f"{Colors.BLUE}Scraped Websites: {Colors.BOLD}{data.get('scraped_websites', 0)}{Colors.ENDC}")
        print(f"{Colors.BLUE}Total Queries: {Colors.BOLD}{data.get('total_queries', 0)}{Colors.ENDC}")
        print(f"{Colors.BLUE}Vector Index Size: {Colors.BOLD}{data.get('vector_index_size', 0)}{Colors.ENDC}")
        
        companies = data.get('companies', [])
        if companies:
            print(f"{Colors.BLUE}Companies: {Colors.BOLD}{', '.join(companies)}{Colors.ENDC}")
        
        print(f"{Colors.CYAN}{'─'*40}{Colors.ENDC}")
    
    async def get_content_summary(self):
        """Get scraped content summary"""
        try:
            async with self.session.get(f"{self.api_url}/scraped-content") as response:
                if response.status == 200:
                    data = await response.json()
                    self.display_content_summary(data)
                else:
                    print(f"{Colors.FAIL}❌ Failed to get content: {response.status}{Colors.ENDC}")
                    
        except Exception as e:
            print(f"{Colors.FAIL}❌ Error getting content: {str(e)}{Colors.ENDC}")
    
    def display_content_summary(self, data: Dict[str, Any]):
        """Display scraped content summary"""
        content = data.get('content', [])
        count = data.get('count', 0)
        
        print(f"\n{Colors.GREEN}{Colors.BOLD}📄 SCRAPED CONTENT SUMMARY:{Colors.ENDC}")
        print(f"{Colors.CYAN}{'─'*50}{Colors.ENDC}")
        print(f"{Colors.BLUE}Total Documents: {Colors.BOLD}{count}{Colors.ENDC}\n")
        
        if content:
            for item in content:
                company = item.get('company', 'Unknown')
                url = item.get('url', 'No URL')
                title = item.get('title', 'No Title')
                content_length = len(item.get('content', ''))
                scraped_at = item.get('scraped_at', 'Unknown')
                
                print(f"{Colors.GREEN}🏢 {company}{Colors.ENDC}")
                print(f"   📎 URL: {url}")
                print(f"   📝 Title: {title}")
                print(f"   📊 Content Length: {content_length:,} characters")
                print(f"   🕒 Scraped: {scraped_at}")
                print()
        else:
            print(f"{Colors.WARNING}ℹ️  No content found. Run 'scrape' command first.{Colors.ENDC}")
        
        print(f"{Colors.CYAN}{'─'*50}{Colors.ENDC}")
    
    def show_help(self):
        """Show detailed help"""
        print(f"\n{Colors.GREEN}{Colors.BOLD}📖 DETAILED HELP:{Colors.ENDC}")
        print(f"{Colors.CYAN}{'─'*60}{Colors.ENDC}")
        
        help_text = """
🕷️  SCRAPE: Scrape content from company websites
   • Fetches latest information from Terracom SA, Workeen.ai, and QRPatrol
   • Builds vector index for efficient retrieval
   • Should be run first before queries

💬 QUERY: Ask questions about the companies
   • Natural language questions about services, features, etc.
   • Examples:
     - "What services does Workeen.ai offer?"
     - "How does QRPatrol work?"
     - "Tell me about Terracom SA's history"

⚖️  COMPARE: Compare companies on specific criteria
   • Analyzes differences and similarities
   • Examples:
     - "services offered"
     - "target market"
     - "technology stack"

📊 STATS: View system statistics
   • Shows scraped content count
   • Query history
   • System performance metrics

📄 CONTENT: View scraped content summary
   • List all scraped documents
   • Content metadata and statistics

❓ HELP: Show this help message

🚪 QUIT: Exit the assistant
        """
        
        print(help_text)
        print(f"{Colors.CYAN}{'─'*60}{Colors.ENDC}")
    
    async def run_interactive(self):
        """Run interactive terminal interface"""
        self.print_header()
        
        # Initial setup check
        print(f"{Colors.WARNING}🔍 Checking system status...{Colors.ENDC}")
        await self.get_stats()
        
        print(f"\n{Colors.GREEN}✅ RAG Assistant is ready!{Colors.ENDC}")
        print(f"{Colors.CYAN}💡 Tip: Start with 'scrape' to fetch latest content{Colors.ENDC}")
        
        while True:
            print()
            self.print_menu()
            
            try:
                command = input(f"{Colors.BOLD}rag-assistant> {Colors.ENDC}").strip().lower()
                
                if command in ['quit', 'exit', 'q']:
                    print(f"\n{Colors.GREEN}👋 Goodbye! Thanks for using Terracom RAG Assistant{Colors.ENDC}")
                    break
                elif command in ['scrape', '1']:
                    await self.scrape_websites()
                elif command in ['query', '2']:
                    await self.query_rag()
                elif command in ['compare', '3']:
                    await self.compare_companies()
                elif command in ['stats', '4']:
                    await self.get_stats()
                elif command in ['content', '5']:
                    await self.get_content_summary()
                elif command in ['help', '6']:
                    self.show_help()
                elif command == '':
                    continue
                else:
                    print(f"{Colors.WARNING}⚠️  Unknown command: {command}{Colors.ENDC}")
                    print(f"{Colors.CYAN}💡 Type 'help' for available commands{Colors.ENDC}")
                    
            except KeyboardInterrupt:
                print(f"\n\n{Colors.GREEN}👋 Goodbye! Thanks for using Terracom RAG Assistant{Colors.ENDC}")
                break
            except Exception as e:
                print(f"{Colors.FAIL}❌ Error: {str(e)}{Colors.ENDC}")

async def main():
    """Main entry point"""
    if len(sys.argv) > 1:
        # Command line arguments for non-interactive mode
        command = sys.argv[1].lower()
        
        async with TerminalRAGAssistant() as assistant:
            if command == 'scrape':
                await assistant.scrape_websites()
            elif command == 'stats':
                await assistant.get_stats()
            elif command == 'query' and len(sys.argv) > 2:
                query = ' '.join(sys.argv[2:])
                await assistant.query_rag(query)
            elif command == 'compare' and len(sys.argv) > 2:
                criteria = ' '.join(sys.argv[2:])
                await assistant.compare_companies(criteria)
            else:
                print(f"Usage: python terminal_rag.py [scrape|stats|query <question>|compare <criteria>]")
                print(f"Or run without arguments for interactive mode")
    else:
        # Interactive mode
        async with TerminalRAGAssistant() as assistant:
            await assistant.run_interactive()

if __name__ == "__main__":
    asyncio.run(main())