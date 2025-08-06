document.addEventListener('DOMContentLoaded', function() {
    console.log('RAG System loaded');
});

function showLoading() {
    const loading = document.getElementById('loading');
    const submitBtn = document.querySelector('.submit-btn');

    if (loading && submitBtn) {
        loading.style.display = 'block';
        submitBtn.disabled = true;
        submitBtn.innerHTML = '⏳ Processing...';
    }
}

// Form validation
document.addEventListener('DOMContentLoaded', function() {
    const form = document.querySelector('.question-form');
    const input = document.querySelector('input[type="text"]');

    if (form && input) {
        form.addEventListener('submit', function(e) {
            const question = input.value.trim();
            if (question.length < 3) {
                e.preventDefault();
                alert('Please enter a question with at least 3 characters.');
                return false;
            }
        });

        // Auto-resize textarea alternative
        input.addEventListener('input', function() {
            this.style.height = 'auto';
            this.style.height = Math.min(this.scrollHeight, 200) + 'px';
        });
    }
});

// API example function
async function queryAPI(question) {
    try {
        const response = await fetch('/api/query', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ question: question })
        });

        const data = await response.json();
        return data;
    } catch (error) {
        console.error('API Error:', error);
        return null;
    }
}
