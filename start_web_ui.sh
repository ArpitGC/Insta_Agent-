#!/bin/bash

echo ""
echo "🎨 Instagram Carousel Generator - Web UI"
echo "=========================================="
echo ""

# Check if GOOGLE_API_KEY is set
if [ -z "$GOOGLE_API_KEY" ]; then
    echo "⚠️  Setting up your API key..."
    echo ""
    echo "📝 Get your FREE Google API key:"
    echo "   👉 https://makersuite.google.com/app/apikey"
    echo ""
    read -p "Paste your API key here: " api_key
    
    if [ -z "$api_key" ]; then
        echo "❌ No API key provided. Exiting..."
        exit 1
    fi
    
    export GOOGLE_API_KEY="$api_key"
    
    # Save to .env file for persistence
    echo "GOOGLE_API_KEY=$api_key" > .env
    
    echo ""
    echo "✅ API key saved!"
    echo ""
    echo "💡 To make it permanent in your shell, run:"
    echo "   echo 'export GOOGLE_API_KEY=\"$api_key\"' >> ~/.zshrc"
    echo ""
else
    echo "✅ Google API Key found!"
    echo ""
fi

echo "🚀 Starting web server..."
echo ""
echo "================================================"
echo "  Open this URL in your browser:"
echo "  👉 http://localhost:5001"
echo "================================================"
echo ""
echo "Press CTRL+C to stop the server"
echo ""

# Run the app
cd "$(dirname "$0")"
.venv/bin/python app.py
