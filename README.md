# Instagram Carousel Generator 🎨

An AI-powered Instagram carousel post generator using **LangChain** and **Google Gemini** (100% free!).

## Features ✨

- 🤖 AI-powered content generation using LangChain agents
- 🎨 Beautiful, customizable carousel images
- 🆓 Completely free using Google Gemini's free tier
- 📱 Instagram-optimized image sizes (1080x1080)
- 🎨 6 pre-designed color schemes
- 🏢 Works on corporate networks (no local AI required)

## Prerequisites 📋

1. **Python 3.8+** installed
2. **Google API Key** (FREE - no credit card needed)

### Get Your FREE Google API Key

1. Visit: https://makersuite.google.com/app/apikey
2. Click "Create API Key"
3. Copy your key

## Quick Start 🚀

### 1. Set up your API key

```bash
export GOOGLE_API_KEY='your-api-key-here'
```

Or add it permanently to your shell:

```bash
echo 'export GOOGLE_API_KEY="your-api-key-here"' >> ~/.zshrc
source ~/.zshrc
```

### 2. Run the setup script

```bash
./setup.sh
```

### 3. Generate your carousel!

```bash
/Users/arpit_mishra73@optum.com/Desktop/Insta/.venv/bin/python main.py
```

## Usage 💻

### Interactive Mode

```bash
python main.py
```

Then follow the prompts:
- Enter your topic (e.g., "AI Tips for Content Creators")
- Choose number of pages (2-10)
- Select a color scheme

### Command Line Mode

```bash
python main.py "Your Topic" <num_pages> <color_scheme>
```

Example:
```bash
python main.py "AI Content Creation Tips" 5 purple
```

## Color Schemes 🎨

Available options:
- `purple` - Professional purple gradient
- `blue` - Fresh blue theme
- `pink` - Vibrant pink style
- `green` - Natural green look
- `dark` - Modern dark theme
- `gradient` - Colorful gradient

## Output 📁

Generated images are saved in the `output/` folder with filenames like:
- `your_topic_page_1.png`
- `your_topic_page_2.png`
- etc.

## Project Structure 📂

```
Insta/
├── main.py                 # Main application
├── content_generator.py    # LangChain agent for content
├── image_generator.py      # Image creation module
├── requirements.txt        # Python dependencies
├── output/                 # Generated images (auto-created)
└── README.md              # This file
```

## How It Works 🔧

1. **Content Generation**: LangChain agent uses Ollama's Llama 3 to create engaging content for each carousel page
2. **Image Creation**: Pillow (PIL) generates beautiful Instagram-ready images with your content
3. **Output**: Saves high-quality PNG images ready to upload to Instagram

## Troubleshooting 🔧

### "Connection refused" error
- Make sure Ollama is running: `ollama serve`
- Check if Llama 3 is installed: `ollama list`

### Font errors
- The app uses system fonts (Helvetica on macOS)
- Falls back to default fonts if not found

### Poor content quality
- Try different prompts/topics
- Experiment with different Ollama models: `ollama pull mistral`

## Customization 🎨

### Change the AI Model

Edit `content_generator.py`:
```python
generator = CarouselContentGenerator(model_name="mistral")  # or "llama2", "codellama", etc.
```

### Add Custom Color Schemes

Edit `image_generator.py` and add to `COLOR_SCHEMES` dictionary.

### Modify Image Size

Edit `image_generator.py`:
```python
INSTAGRAM_SIZE = (1080, 1350)  # For portrait posts
```

## Examples 📸

Generate a 7-page carousel about Python tips:
```bash
python main.py "Python Programming Tips" 7 blue
```

Generate marketing content:
```bash
python main.py "Social Media Marketing Hacks" 5 pink
```

## Credits 💝

Built with:
- [LangChain](https://github.com/langchain-ai/langchain) - LLM framework
- [Ollama](https://ollama.ai) - Local LLM runtime
- [Pillow](https://python-pillow.org/) - Image processing

## License 📄

Free to use and modify for your Instagram content creation!

---

**Happy Creating! 🎨✨**
