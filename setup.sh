#!/bin/bash

echo "🎨 Instagram Carousel Generator Setup"
echo "======================================"
echo ""

# Check if GOOGLE_API_KEY is set
if [ -z "$GOOGLE_API_KEY" ]; then
    echo "❌ Google API Key not found!"
    echo ""
    echo "📝 To get your FREE Google API key:"
    echo "   1. Visit: https://makersuite.google.com/app/apikey"
    echo "   2. Click 'Create API Key'"
    echo "   3. Copy your key"
    echo ""
    echo "💾 Then set it up:"
    echo "   export GOOGLE_API_KEY='your-api-key-here'"
    echo ""
    echo "   Or add it to your ~/.zshrc file for permanent setup:"
    echo "   echo 'export GOOGLE_API_KEY=\"your-api-key-here\"' >> ~/.zshrc"
    echo "   source ~/.zshrc"
    echo ""
    exit 1
else
    echo "✅ Google API Key found!"
    echo ""
fi

# Install dependencies
echo "📦 Installing Python dependencies..."
pip install -q -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully!"
    echo ""
    echo "🚀 You're all set! Run the app with:"
    echo "   python main.py"
    echo ""
else
    echo "❌ Failed to install dependencies"
    exit 1
fi
