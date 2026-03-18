"""
Web UI for Instagram Carousel Generator
"""
from flask import Flask, render_template, request, jsonify, send_file, Response, stream_with_context
from content_generator_gemini import CarouselContentGenerator
from image_generator import CarouselImageGenerator
import os
import zipfile
import shutil
from datetime import datetime
from dotenv import load_dotenv
import json
import time

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max
OUTPUT_DIR = "output"
TEMP_DIR = "temp_zips"

# Create necessary directories
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)


@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate_carousel():
    """Generate carousel based on user input with progress updates"""
    try:
        # Get form data
        data = request.get_json()
        topic = data.get('topic', '').strip()
        num_pages = int(data.get('num_pages', 5))
        color_scheme = data.get('color_scheme', 'purple')
        
        # Validation
        if not topic:
            return jsonify({'error': 'Topic is required'}), 400
        
        if not (2 <= num_pages <= 10):
            return jsonify({'error': 'Number of pages must be between 2 and 10'}), 400
        
        # Generate content (this is the slowest part)
        print(f"📝 Generating content for: {topic}")
        start_time = time.time()
        
        try:
            content_generator = CarouselContentGenerator()
            pages = content_generator.generate_carousel_content(topic, num_pages)
            content_time = time.time() - start_time
            print(f"✅ Content generated in {content_time:.2f}s")
        except Exception as e:
            return jsonify({
                'error': 'Failed to generate content. Make sure GOOGLE_API_KEY is set.',
                'details': str(e)
            }), 500
        
        # Generate images (now faster with parallel processing)
        print(f"🎨 Generating {num_pages} images...")
        image_start = time.time()
        
        image_generator = CarouselImageGenerator(color_scheme=color_scheme, output_dir=OUTPUT_DIR)
        filename_prefix = f"{topic.replace(' ', '_').lower()}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        image_paths = image_generator.generate_images(pages, filename_prefix=filename_prefix)
        
        image_time = time.time() - image_start
        print(f"✅ Images generated in {image_time:.2f}s")
        
        # Create a zip file
        zip_filename = f"{filename_prefix}.zip"
        zip_path = os.path.join(TEMP_DIR, zip_filename)
        
        with zipfile.ZipFile(zip_path, 'w') as zipf:
            for img_path in image_paths:
                zipf.write(img_path, os.path.basename(img_path))
        
        total_time = time.time() - start_time
        
        # Return success with timing info
        return jsonify({
            'success': True,
            'message': f'Generated {len(pages)} carousel images in {total_time:.1f}s!',
            'pages': pages,
            'download_url': f'/download/{zip_filename}',
            'num_images': len(image_paths),
            'timing': {
                'content': f"{content_time:.1f}s",
                'images': f"{image_time:.1f}s",
                'total': f"{total_time:.1f}s"
            }
        })
        
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/download/<filename>')
def download_file(filename):
    """Download generated carousel zip file"""
    try:
        zip_path = os.path.join(TEMP_DIR, filename)
        if os.path.exists(zip_path):
            return send_file(zip_path, as_attachment=True, download_name=filename)
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/health')
def health_check():
    """Health check endpoint"""
    api_key = os.getenv('GOOGLE_API_KEY')
    return jsonify({
        'status': 'healthy',
        'api_key_set': bool(api_key)
    })


@app.route('/cleanup', methods=['POST'])
def cleanup_files():
    """Clean up old generated files"""
    try:
        # Clean output directory
        for file in os.listdir(OUTPUT_DIR):
            file_path = os.path.join(OUTPUT_DIR, file)
            if os.path.isfile(file_path):
                os.remove(file_path)
        
        # Clean temp zips
        for file in os.listdir(TEMP_DIR):
            file_path = os.path.join(TEMP_DIR, file)
            if os.path.isfile(file_path):
                os.remove(file_path)
        
        return jsonify({'success': True, 'message': 'Cleanup completed'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    # Check for API key
    if not os.getenv('GOOGLE_API_KEY'):
        print("\n" + "="*60)
        print("⚠️  WARNING: GOOGLE_API_KEY environment variable not set!")
        print("="*60)
        print("\nTo use this app, you need a Google API key:")
        print("1. Get one FREE at: https://makersuite.google.com/app/apikey")
        print("2. Set it: export GOOGLE_API_KEY='your-key-here'")
        print("3. Restart the server\n")
        print("="*60 + "\n")
    
    print("\n" + "="*60)
    print("🎨 Instagram Carousel Generator - Web UI")
    print("="*60)
    print("\n🚀 Server starting at: http://localhost:5001")
    print("📱 Open this URL in your browser to use the app!\n")
    print("Press CTRL+C to stop the server\n")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5001)



    
