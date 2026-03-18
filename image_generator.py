"""
Image generator for Instagram carousel posts
"""
from PIL import Image, ImageDraw, ImageFont
from typing import List, Dict, Tuple
import os
import textwrap
from concurrent.futures import ThreadPoolExecutor


class CarouselImageGenerator:
    """Generate visually appealing images for Instagram carousel posts"""
    
    # Instagram carousel optimal size
    INSTAGRAM_SIZE = (1080, 1080)
    
    # Color schemes (you can customize these)
    COLOR_SCHEMES = {
        "purple": {
            "background": "#6C5CE7",
            "title": "#FFFFFF",
            "content": "#F0F0F0",
            "accent": "#A29BFE"
        },
        "blue": {
            "background": "#0984E3",
            "title": "#FFFFFF",
            "content": "#DFE6E9",
            "accent": "#74B9FF"
        },
        "pink": {
            "background": "#FD79A8",
            "title": "#FFFFFF",
            "content": "#FFFFFF",
            "accent": "#FDCB6E"
        },
        "green": {
            "background": "#00B894",
            "title": "#FFFFFF",
            "content": "#FFFFFF",
            "accent": "#55EFC4"
        },
        "dark": {
            "background": "#2D3436",
            "title": "#FFFFFF",
            "content": "#DFE6E9",
            "accent": "#FDCB6E"
        },
        "gradient": {
            "background": "#FF6B6B",
            "title": "#FFFFFF",
            "content": "#FFFFFF",
            "accent": "#4ECDC4"
        }
    }
    
    def __init__(self, color_scheme: str = "purple", output_dir: str = "output"):
        """
        Initialize the image generator
        
        Args:
            color_scheme: Color scheme to use (purple, blue, pink, green, dark, gradient)
            output_dir: Directory to save generated images
        """
        self.color_scheme = self.COLOR_SCHEMES.get(color_scheme, self.COLOR_SCHEMES["purple"])
        self.output_dir = output_dir
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
    def generate_images(self, pages: List[Dict[str, str]], filename_prefix: str = "carousel") -> List[str]:
        """
        Generate images for all carousel pages (now with parallel processing!)
        
        Args:
            pages: List of page dictionaries with 'page', 'title', and 'content'
            filename_prefix: Prefix for output filenames
            
        Returns:
            List of generated image file paths
        """
        image_paths = []
        
        # Use ThreadPoolExecutor for parallel image generation
        with ThreadPoolExecutor(max_workers=4) as executor:
            futures = []
            for page in pages:
                page_num = page.get("page", 1)
                title = page.get("title", "")
                content = page.get("content", "")
                
                # Submit image generation task
                future = executor.submit(
                    self._create_page_image, 
                    page_num, title, content, filename_prefix, len(pages)
                )
                futures.append(future)
            
            # Collect results
            for future in futures:
                filepath = future.result()
                image_paths.append(filepath)
                print(f"✅ Generated: {filepath}")
        
        return sorted(image_paths)  # Ensure correct order
    
    def _create_page_image(self, page_num: int, title: str, content: str, 
                          filename_prefix: str, total_pages: int) -> str:
        """Create a single carousel page image"""
        
        # Create image
        img = Image.new('RGB', self.INSTAGRAM_SIZE, color=self.color_scheme["background"])
        draw = ImageDraw.Draw(img)
        
        # Load fonts (using default if custom fonts not available)
        try:
            title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 72)
            content_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 42)
            page_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 36)
        except:
            # Fallback to default font
            title_font = ImageFont.load_default()
            content_font = ImageFont.load_default()
            page_font = ImageFont.load_default()
        
        # Draw page number indicator at top right
        page_indicator = f"{page_num}/{total_pages}"
        draw.text((950, 50), page_indicator, fill=self.color_scheme["title"], font=page_font)
        
        # Draw accent circle (decorative element)
        draw.ellipse([50, 50, 150, 150], fill=self.color_scheme["accent"])
        
        # Wrap and draw title
        title_y = 250
        wrapped_title = textwrap.fill(title, width=20)
        draw.text((100, title_y), wrapped_title, fill=self.color_scheme["title"], 
                 font=title_font)
        
        # Draw separator line
        draw.rectangle([100, title_y + 150, 980, title_y + 155], fill=self.color_scheme["accent"])
        
        # Wrap and draw content
        content_y = title_y + 200
        wrapped_content = textwrap.fill(content, width=35)
        draw.text((100, content_y), wrapped_content, fill=self.color_scheme["content"], 
                 font=content_font)
        
        # Add bottom accent bar
        draw.rectangle([0, 1020, 1080, 1080], fill=self.color_scheme["accent"])
        
        # Save image
        filepath = os.path.join(self.output_dir, f"{filename_prefix}_page_{page_num}.png")
        img.save(filepath, quality=95)
        
        return filepath


if __name__ == "__main__":
    # Test the image generator
    generator = CarouselImageGenerator(color_scheme="purple")
    
    test_pages = [
        {"page": 1, "title": "AI Content Creation", "content": "Discover how AI is revolutionizing content creation for Instagram!"},
        {"page": 2, "title": "Why It Matters", "content": "Save hours of work while creating engaging, high-quality posts."},
        {"page": 3, "title": "Get Started Today", "content": "Follow for more AI tips and tricks! ❤️"}
    ]
    
    paths = generator.generate_images(test_pages, "test_carousel")
    print(f"\n✅ Generated {len(paths)} images!")
