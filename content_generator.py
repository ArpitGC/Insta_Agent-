"""
LangChain Agent for generating Instagram carousel content using Ollama
"""
from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from typing import List, Dict
import json


class CarouselContentGenerator:
    """Agent that generates content for Instagram carousel posts"""
    
    def __init__(self, model_name: str = "llama3"):
        """
        Initialize the content generator with Ollama
        
        Args:
            model_name: Name of the Ollama model to use (default: llama3)
        """
        self.llm = Ollama(model=model_name, temperature=0.7)
        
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
        result = chain.run(topic=topic, num_pages=num_pages)
        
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
