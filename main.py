"""
Instagram Carousel Generator
Main application script
"""
from content_generator_gemini import CarouselContentGenerator
from image_generator import CarouselImageGenerator
import sys
import os


def print_banner():
    """Print application banner"""
    print("\n" + "="*60)
    print("🎨 Instagram Carousel Generator with LangChain & Ollama 🤖")
    print("="*60 + "\n")


def get_user_input():
    """Get user input for carousel generation"""
    print("Let's create your Instagram carousel!\n")
    
    # Get topic
    topic = input("📝 What's your carousel topic? (e.g., 'AI Tips for Creators'): ").strip()
    if not topic:
        print("❌ Topic cannot be empty!")
        sys.exit(1)
    
    # Get number of pages
    while True:
        try:
            num_pages = int(input("📄 How many pages? (2-10): ").strip())
            if 2 <= num_pages <= 10:
                break
            else:
                print("⚠️ Please enter a number between 2 and 10")
        except ValueError:
            print("⚠️ Please enter a valid number")
    
    # Get color scheme
    print("\n🎨 Available color schemes:")
    schemes = ["purple", "blue", "pink", "green", "dark", "gradient"]
    for i, scheme in enumerate(schemes, 1):
        print(f"  {i}. {scheme.capitalize()}")
    
    while True:
        choice = input(f"\nChoose a color scheme (1-{len(schemes)}, default=1): ").strip()
        if not choice:
            color_scheme = "purple"
            break
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(schemes):
                color_scheme = schemes[idx]
                break
            else:
                print(f"⚠️ Please enter a number between 1 and {len(schemes)}")
        except ValueError:
            print("⚠️ Please enter a valid number")
    
    return topic, num_pages, color_scheme


def main():
    """Main application function"""
    print_banner()
    
    # Check if running in interactive mode or with arguments
    if len(sys.argv) > 1:
        # Command line mode
        if len(sys.argv) < 3:
            print("Usage: python main.py <topic> <num_pages> [color_scheme]")
            print("Example: python main.py 'AI Tips' 5 purple")
            sys.exit(1)
        
        topic = sys.argv[1]
        num_pages = int(sys.argv[2])
        color_scheme = sys.argv[3] if len(sys.argv) > 3 else "purple"
    else:
        # Interactive mode
        topic, num_pages, color_scheme = get_user_input()
    
    print(f"\n{'='*60}")
    print(f"📋 Topic: {topic}")
    print(f"📄 Pages: {num_pages}")
    print(f"🎨 Color: {color_scheme}")
    print(f"{'='*60}\n")
    
    try:
        # Step 1: Generate content using LangChain agent
        print("🔥 STEP 1: Generating content with AI...\n")
        content_generator = CarouselContentGenerator()
        pages = content_generator.generate_carousel_content(topic, num_pages)
        
        print("\n✅ Content generated successfully!\n")
        
        # Display generated content
        print("📝 Generated Content Preview:")
        print("-" * 60)
        for page in pages:
            print(f"\n📄 Page {page['page']}:")
            print(f"   Title: {page['title']}")
            print(f"   Content: {page['content'][:60]}..." if len(page['content']) > 60 else f"   Content: {page['content']}")
        
        # Step 2: Generate images
        print(f"\n{'='*60}")
        print("🎨 STEP 2: Creating beautiful images...\n")
        image_generator = CarouselImageGenerator(color_scheme=color_scheme)
        image_paths = image_generator.generate_images(pages, filename_prefix=topic.replace(" ", "_").lower())
        
        # Success message
        print(f"\n{'='*60}")
        print("🎉 SUCCESS! Your carousel is ready!")
        print(f"{'='*60}")
        print(f"\n📁 Images saved in: ./output/")
        print(f"📸 Total images: {len(image_paths)}")
        print("\nGenerated files:")
        for i, path in enumerate(image_paths, 1):
            print(f"  {i}. {path}")
        
        print(f"\n💡 Next steps:")
        print("   1. Check the 'output' folder")
        print("   2. Review the images")
        print("   3. Upload to Instagram as a carousel post!")
        print(f"\n{'='*60}\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Setup Instructions:")
        print("   1. Get a FREE Google API key: https://makersuite.google.com/app/apikey")
        print("   2. Set it in your environment:")
        print("      export GOOGLE_API_KEY='your-key-here'")
        print("   3. Run the script again!")
        sys.exit(1)


if __name__ == "__main__":
    main()
