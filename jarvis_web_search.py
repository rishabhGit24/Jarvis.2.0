"""
JARVIS Web Search Engine
Provides web search capabilities for complex queries
Shows search progress and returns relevant results
"""

import requests
import json
import time
from typing import Dict, List, Optional, Any
import config


class JarvisWebSearchEngine:
    """Web search engine for complex queries"""
    
    def __init__(self):
        # Using DuckDuckGo Instant Answer API (no API key required)
        self.search_url = "https://api.duckduckgo.com/"
        self.web_search_url = "https://html.duckduckgo.com/html/"
        
        print("✅ Web Search Engine initialized")
    
    def search_web(self, query: str, max_results: int = 5) -> Dict[str, Any]:
        """Search the web for information"""
        try:
            print(f"🔍 Searching the web for: {query}")
            
            # Use DuckDuckGo Instant Answer API first
            params = {
                'q': query,
                'format': 'json',
                'no_html': '1',
                'skip_disambig': '1'
            }
            
            response = requests.get(self.search_url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            # Extract relevant information
            result = {
                'query': query,
                'abstract': data.get('Abstract', ''),
                'abstract_text': data.get('AbstractText', ''),
                'definition': data.get('Definition', ''),
                'answer': data.get('Answer', ''),
                'answer_type': data.get('AnswerType', ''),
                'entity': data.get('Entity', ''),
                'heading': data.get('Heading', ''),
                'image': data.get('Image', ''),
                'infobox': data.get('Infobox', {}),
                'related_topics': data.get('RelatedTopics', []),
                'type': data.get('Type', ''),
                'url': data.get('AbstractURL', ''),
                'sources': []
            }
            
            # Add related topics as sources
            for topic in result['related_topics'][:max_results]:
                if isinstance(topic, dict) and 'Text' in topic:
                    result['sources'].append({
                        'title': topic.get('FirstURL', '').split('/')[-1].replace('_', ' '),
                        'snippet': topic.get('Text', ''),
                        'url': topic.get('FirstURL', '')
                    })
            
            return result
            
        except Exception as e:
            print(f"Web search error: {e}")
            return {
                'query': query,
                'error': str(e),
                'abstract': '',
                'sources': []
            }
    
    def format_search_result(self, search_result: Dict[str, Any]) -> str:
        """Format search result for display"""
        if search_result.get('error'):
            return f"I encountered an issue while searching: {search_result['error']}"
        
        # Start with the main answer/abstract
        response_parts = []
        
        if search_result.get('answer'):
            response_parts.append(f"**Answer:** {search_result['answer']}")
        
        if search_result.get('abstract_text'):
            response_parts.append(f"**Information:** {search_result['abstract_text']}")
        elif search_result.get('abstract'):
            response_parts.append(f"**Information:** {search_result['abstract']}")
        
        if search_result.get('definition'):
            response_parts.append(f"**Definition:** {search_result['definition']}")
        
        # Add related information
        if search_result.get('sources'):
            response_parts.append("\n**Related Information:**")
            for i, source in enumerate(search_result['sources'][:3], 1):
                if source.get('snippet'):
                    response_parts.append(f"{i}. {source['snippet'][:200]}...")
        
        if response_parts:
            return "\n".join(response_parts)
        else:
            return "I found some information, but couldn't extract a clear answer. Let me try a different approach."
    
    def is_complex_query(self, query: str) -> bool:
        """Determine if a query requires web search"""
        complex_keywords = [
            'latest', 'recent', 'news', 'current', 'today', 'now',
            'what is', 'who is', 'when did', 'where is', 'how does',
            'explain', 'tell me about', 'information about',
            'weather', 'stock', 'price', 'market', 'cryptocurrency',
            'movie', 'book', 'celebrity', 'famous', 'history',
            'science', 'technology', 'research', 'study',
            'recipe', 'how to', 'tutorial', 'guide'
        ]
        
        query_lower = query.lower()
        
        # Check for complex keywords
        if any(keyword in query_lower for keyword in complex_keywords):
            return True
        
        # Check for question words
        if any(word in query_lower for word in ['what', 'who', 'when', 'where', 'why', 'how']):
            return True
        
        # Check for long queries (likely complex)
        if len(query.split()) > 5:
            return True
        
        return False
    
    def search_with_progress(self, query: str) -> str:
        """Search with progress indication"""
        print("🌐 Initiating web search...")
        time.sleep(0.5)  # Brief pause for UX
        
        search_result = self.search_web(query)
        
        if search_result.get('error'):
            return f"I'm having trouble accessing web information right now, Mr. Bharadwaj Sir. {search_result['error']}"
        
        formatted_result = self.format_search_result(search_result)
        
        if formatted_result and not search_result.get('error'):
            return f"Based on my web search, Mr. Bharadwaj Sir:\n\n{formatted_result}"
        else:
            return "I couldn't find specific information on that topic, Mr. Bharadwaj Sir. Would you like me to try a different search query?"


# Global instance
web_search_engine = JarvisWebSearchEngine()


# Helper function
def search_web_for_query(query: str) -> str:
    """Search the web for a query"""
    return web_search_engine.search_with_progress(query)
