// DOM Elements
const form = document.getElementById('carouselForm');
const generateBtn = document.getElementById('generateBtn');
const resultsDiv = document.getElementById('results');
const errorDiv = document.getElementById('error');
const loadingDiv = document.getElementById('loading');
const resultContent = document.getElementById('resultContent');
const downloadBtn = document.getElementById('downloadBtn');
const apiStatus = document.getElementById('apiStatus');

// Slider sync
const numPagesInput = document.getElementById('num_pages');
const pageSlider = document.getElementById('pageSlider');

pageSlider.addEventListener('input', (e) => {
    numPagesInput.value = e.target.value;
});

numPagesInput.addEventListener('input', (e) => {
    pageSlider.value = e.target.value;
});

// Check API status on load
checkApiStatus();

async function checkApiStatus() {
    try {
        const response = await fetch('/health');
        const data = await response.json();
        
        if (data.api_key_set) {
            apiStatus.innerHTML = '✅ Google API Key configured';
            apiStatus.style.color = '#48bb78';
        } else {
            apiStatus.innerHTML = '⚠️ Google API Key not set - <a href="https://makersuite.google.com/app/apikey" target="_blank" style="color: #ffd700;">Get one FREE here</a>';
            apiStatus.style.color = '#f6ad55';
        }
    } catch (error) {
        apiStatus.innerHTML = '❌ Server error';
        apiStatus.style.color = '#f56565';
    }
}

// Form submission
form.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    // Hide previous results/errors
    resultsDiv.style.display = 'none';
    errorDiv.style.display = 'none';
    
    // Get form data
    const formData = {
        topic: document.getElementById('topic').value,
        num_pages: parseInt(document.getElementById('num_pages').value),
        color_scheme: document.querySelector('input[name="color_scheme"]:checked').value
    };
    
    // Show loading
    showLoading('🤖 Generating AI content... (this takes 5-15 seconds)', true);
    
    try {
        const response = await fetch('/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Failed to generate carousel');
        }
        
        // Update loading message
        updateLoadingMessage('🎨 Creating beautiful images... (almost done!)');
        
        // Wait a moment for visual feedback
        await new Promise(resolve => setTimeout(resolve, 500));
        
        // Hide loading
        hideLoading();
        
        // Show results with timing
        displayResults(data);
        
        // Show success notification
        if (data.timing) {
            console.log(`⚡ Generation completed in ${data.timing.total}`);
            console.log(`   Content: ${data.timing.content}`);
            console.log(`   Images: ${data.timing.images}`);
        }
        
    } catch (error) {
        hideLoading();
        showError(error.message);
    }
});

function showLoading(message, showBtn = false) {
    loadingDiv.style.display = 'flex';
    document.getElementById('loadingMessage').textContent = message;
    
    if (showBtn) {
        generateBtn.disabled = true;
        document.querySelector('.btn-text').style.display = 'none';
        document.querySelector('.btn-loading').style.display = 'inline-block';
    }
}

function updateLoadingMessage(message) {
    document.getElementById('loadingMessage').textContent = message;
}

function hideLoading() {
    loadingDiv.style.display = 'none';
    generateBtn.disabled = false;
    document.querySelector('.btn-text').style.display = 'inline-block';
    document.querySelector('.btn-loading').style.display = 'none';
}

function showError(message) {
    errorDiv.style.display = 'block';
    document.getElementById('errorMessage').textContent = message;
    
    // Scroll to error
    errorDiv.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function displayResults(data) {
    // Build results HTML
    let html = `
        <div class="result-stats">
            <p><strong>📊 Generated:</strong> ${data.num_images} carousel images</p>
            <p><strong>🎨 Theme:</strong> ${document.querySelector('input[name="color_scheme"]:checked').value}</p>
    `;
    
    // Add timing info if available
    if (data.timing) {
        html += `<p><strong>⚡ Speed:</strong> ${data.timing.total} (AI: ${data.timing.content}, Images: ${data.timing.images})</p>`;
    }
    
    html += `
        </div>
        <div class="result-preview">
            <h3>📄 Content Preview:</h3>
    `;
    
    // Add each page
    data.pages.forEach(page => {
        html += `
            <div class="page-card">
                <span class="page-number">Page ${page.page}</span>
                <div class="page-title">${page.title}</div>
                <div class="page-content">${page.content}</div>
            </div>
        `;
    });
    
    html += '</div>';
    
    resultContent.innerHTML = html;
    
    // Set download link
    downloadBtn.href = data.download_url;
    
    // Show results
    resultsDiv.style.display = 'block';
    
    // Scroll to results
    resultsDiv.scrollIntoView({ behavior: 'smooth', block: 'start' });
    
    // Confetti effect (optional)
    celebrate();
}

function celebrate() {
    // Simple celebration animation
    const originalTitle = document.title;
    document.title = '🎉 Carousel Ready!';
    setTimeout(() => {
        document.title = originalTitle;
    }, 3000);
}

// Add some interactivity to color options
document.querySelectorAll('.color-option label').forEach(label => {
    label.addEventListener('click', function() {
        // Visual feedback
        this.style.transform = 'scale(0.95)';
        setTimeout(() => {
            this.style.transform = 'scale(1)';
        }, 100);
    });
});
