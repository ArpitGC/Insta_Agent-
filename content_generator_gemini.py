"""
LangChain Agent for generating Instagram carousel content using Google Gemini (FREE)
"""
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from typing import List, Dict
import json
import os
import ssl
import certifi

# Fix for corporate SSL/proxy issues
os.environ['REQUESTS_CA_BUNDLE'] = ''
os.environ['CURL_CA_BUNDLE'] = ''
os.environ['SSL_CERT_FILE'] = ''


class CarouselContentGenerator:
    """Agent that generates content for Instagram carousel posts"""
    
    def __init__(self, api_key: str = None):
        """
        Initialize the content generator with Google Gemini
        
        Args:
            api_key: Google API key (will look for GOOGLE_API_KEY env variable if not provided)
        """
        # Get API key from environment if not provided
        if api_key is None:
            api_key = os.getenv("GOOGLE_API_KEY")
            
        if not api_key:
            raise ValueError(
                "Google API key is required. Get one for FREE at: https://makersuite.google.com/app/apikey\n"
                "Then set it as: export GOOGLE_API_KEY='your-key-here'"
            )
        
        # Disable SSL verification for corporate proxies (DEVELOPMENT ONLY!)
        import httpx
        http_client = httpx.Client(verify=False)
        
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",  # Faster model!
            google_api_key=api_key,
            temperature=0.7,
            max_output_tokens=2048,
            timeout=30,  # 30 second timeout
            client=http_client
        )
        
    def generate_carousel_content(self, topic: str, num_pages: int) -> List[Dict[str, str]]:
        """
        Generate content for a carousel post
        
        Args:
            topic: The main topic/theme for the carousel
            num_pages: Number of pages/slides to generate
            
        Returns:
            List of dictionaries with 'title' and 'content' for each page
        """
        # Create a prompt template
        template = """You are an Instagram content creator expert. Create engaging content for a carousel post.

Topic: {topic}
Number of Pages: {num_pages}

Create {num_pages} pages for an Instagram carousel post. Each page should have:
1. A catchy title (max 10 words)
2. Engaging content (max 50 words)

Make it visually appealing, use hooks, and ensure each page flows naturally to the next.
The first page should grab attention, middle pages should provide value, and the last page should have a call-to-action.

Return ONLY a JSON array in this exact format:
[
  {{"page": 1, "title": "Your Title Here", "content": "Your content here"}},
  {{"page": 2, "title": "Your Title Here", "content": "Your content here"}}
]

Do not include any other text, explanations, or markdown formatting. Just the JSON array.
"""
        
        prompt = PromptTemplate(
            input_variables=["topic", "num_pages"],
            template=template
        )
        
        # Create the chain
        chain = LLMChain(llm=self.llm, prompt=prompt)
        
        # Generate content
        print(f"🤖 Generating content for {num_pages} pages about '{topic}'...")
        
        try:
            import time
            start_time = time.time()
            result = chain.run(topic=topic, num_pages=num_pages)
            elapsed = time.time() - start_time
            print(f"✅ AI responded in {elapsed:.2f}s")
        except Exception as e:
            print(f"❌ AI Error: {e}")
            raise Exception(f"AI generation failed: {str(e)}")
        
        # Parse the JSON response
        try:
            # Try to find JSON array in the response
            result = result.strip()
            
            # Remove markdown code blocks if present
            if result.startswith("```"):
                lines = result.split("\n")
                result = "\n".join(lines[1:-1])
            
            # Try to extract JSON array
            start_idx = result.find("[")
            end_idx = result.rfind("]") + 1
            
            if start_idx != -1 and end_idx > start_idx:
                json_str = result[start_idx:end_idx]
                pages = json.loads(json_str)
                return pages
            else:
                raise ValueError("No JSON array found in response")
                
        except Exception as e:
            print(f"⚠️ Error parsing JSON: {e}")
            print(f"Raw response: {result}")
            
            # Fallback: create manual structure
            return self._create_fallback_content(topic, num_pages)
    
    def _create_fallback_content(self, topic: str, num_pages: int) -> List[Dict[str, str]]:
        """Fallback content generation if JSON parsing fails"""
        print("⚠️ Using fallback content generation...")
        
        pages = []
        for i in range(num_pages):
            if i == 0:
                pages.append({
                    "page": i + 1,
                    "title": f"{topic} - Let's Dive In!",
                    "content": f"Discover everything you need to know about {topic}. Swipe to learn more! 👉"
                })
            elif i == num_pages - 1:
                pages.append({
                    "page": i + 1,
                    "title": "Take Action Now!",
                    "content": f"Ready to implement what you learned about {topic}? Follow for more tips! ❤️"
                })
            else:
                pages.append({
                    "page": i + 1,
                    "title": f"{topic} - Tip #{i}",
                    "content": f"Key insight #{i} about {topic}. Keep swiping for more valuable information!"
                })
        
        return pages


if __name__ == "__main__":
    # Test the content generator
    generator = CarouselContentGenerator()
    
    topic = "AI and Content Creation"
    num_pages = 5
    
    content = generator.generate_carousel_content(topic, num_pages)
    
    print("\n✅ Generated Content:")
    print("-" * 50)
    for page in content:
        print(f"\nPage {page['page']}:")
        print(f"Title: {page['title']}")
        print(f"Content: {page['content']}")
