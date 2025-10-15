// Dashboard JavaScript functionality

let currentFiles = [];

// Initialize dashboard on page load
document.addEventListener('DOMContentLoaded', function() {
    loadStats();
    loadFiles();
    setupFileUpload();
});

// Setup file upload with drag and drop
function setupFileUpload() {
    const fileInput = document.getElementById('file-input');
    const uploadArea = fileInput.parentElement;
    
    uploadArea.classList.add('upload-area');
    
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        uploadArea.addEventListener(eventName, preventDefaults, false);
    });
    
    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }
    
    ['dragenter', 'dragover'].forEach(eventName => {
        uploadArea.addEventListener(eventName, highlight, false);
    });
    
    ['dragleave', 'drop'].forEach(eventName => {
        uploadArea.addEventListener(eventName, unhighlight, false);
    });
    
    function highlight(e) {
        uploadArea.classList.add('dragover');
    }
    
    function unhighlight(e) {
        uploadArea.classList.remove('dragover');
    }
    
    uploadArea.addEventListener('drop', handleDrop, false);
    
    function handleDrop(e) {
        const dt = e.dataTransfer;
        const files = dt.files;
        fileInput.files = files;
    }
}

// Load dashboard statistics
async function loadStats() {
    try {
        const response = await fetch('/api/v1/stats');
        const stats = await response.json();
        
        document.getElementById('total-files').textContent = stats.total_files;
        document.getElementById('total-reviews').textContent = stats.total_reviews;
        document.getElementById('avg-score').textContent = stats.average_scores.overall;
        document.getElementById('languages-count').textContent = stats.language_distribution.length;
        
    } catch (error) {
        console.error('Error loading stats:', error);
        showToast('Error loading statistics', 'error');
    }
}

// Load files list
async function loadFiles() {
    try {
        const response = await fetch('/api/v1/files');
        currentFiles = await response.json();
        displayFiles(currentFiles);
    } catch (error) {
        console.error('Error loading files:', error);
        showToast('Error loading files', 'error');
    }
}

// Display files in the UI
function displayFiles(files) {
    const filesList = document.getElementById('files-list');
    
    if (files.length === 0) {
        filesList.innerHTML = `
            <div class="text-center py-4">
                <i class="fas fa-file-code fa-3x text-muted mb-3"></i>
                <h5 class="text-muted">No files uploaded yet</h5>
                <p class="text-muted">Upload a code file to get started with automated code review</p>
            </div>
        `;
        return;
    }
    
    filesList.innerHTML = files.map(file => `
        <div class="file-item">
            <div class="d-flex justify-content-between align-items-center">
                <div class="flex-grow-1">
                    <h6 class="mb-1">
                        <i class="fas fa-file-code text-primary"></i>
                        ${file.filename}
                    </h6>
                    <small class="text-muted">
                        <i class="fas fa-calendar"></i> ${formatDate(file.created_at)}
                        <span class="language-badge ms-2">${getLanguageFromFilename(file.filename)}</span>
                    </small>
                </div>
                <div class="d-flex align-items-center gap-2">
                    ${file.overall_score > 0 ? `
                        <span class="score-badge ${getScoreClass(file.overall_score)}">
                            ${file.overall_score.toFixed(1)}/10
                        </span>
                        <button class="btn btn-sm btn-outline-primary" onclick="viewReview(${file.id})">
                            <i class="fas fa-eye"></i> View Review
                        </button>
                    ` : `
                        <button class="btn btn-sm btn-success" onclick="reviewFile(${file.id})">
                            <i class="fas fa-play"></i> Review
                        </button>
                    `}
                    <button class="btn btn-sm btn-outline-danger" onclick="deleteFile(${file.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
            </div>
        </div>
    `).join('');
}

// Upload file and start review
async function uploadFile() {
    const fileInput = document.getElementById('file-input');
    const file = fileInput.files[0];
    
    if (!file) {
        showToast('Please select a file to upload', 'warning');
        return;
    }
    
    const formData = new FormData();
    formData.append('file', file);
    
    try {
        showLoading(true);
        const response = await fetch('/api/v1/upload', {
            method: 'POST',
            body: formData
        });
        
        const result = await response.json();
        
        if (response.ok) {
            showToast('File uploaded successfully', 'success');
            // Automatically start review
            await reviewFile(result.file_id);
            fileInput.value = '';
        } else {
            showToast(result.detail || 'Upload failed', 'error');
        }
    } catch (error) {
        console.error('Upload error:', error);
        showToast('Upload failed', 'error');
    } finally {
        showLoading(false);
    }
}

// Review direct code input
async function reviewDirectCode() {
    const filename = document.getElementById('filename-input').value;
    const code = document.getElementById('code-input').value;
    
    if (!filename || !code) {
        showToast('Please provide both filename and code', 'warning');
        return;
    }
    
    try {
        showLoading(true);
        const response = await fetch('/api/v1/review', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                filename: filename,
                content: code,
                language: getLanguageFromFilename(filename)
            })
        });
        
        const result = await response.json();
        
        if (response.ok) {
            showToast('Code review completed', 'success');
            displayReviewResult(result);
            // Clear inputs
            document.getElementById('filename-input').value = '';
            document.getElementById('code-input').value = '';
        } else {
            showToast(result.detail || 'Review failed', 'error');
        }
    } catch (error) {
        console.error('Review error:', error);
        showToast('Review failed', 'error');
    } finally {
        showLoading(false);
    }
}

// Review uploaded file
async function reviewFile(fileId) {
    try {
        showLoading(true);
        const response = await fetch(`/api/v1/review/${fileId}`, {
            method: 'POST'
        });
        
        const result = await response.json();
        
        if (response.ok) {
            showToast('Code review completed', 'success');
            displayReviewResult(result);
            loadFiles(); // Refresh files list
            loadStats(); // Refresh stats
        } else {
            showToast(result.detail || 'Review failed', 'error');
        }
    } catch (error) {
        console.error('Review error:', error);
        showToast('Review failed', 'error');
    } finally {
        showLoading(false);
    }
}

// View existing review
async function viewReview(fileId) {
    try {
        const response = await fetch(`/api/v1/files/${fileId}`);
        const result = await response.json();
        
        if (response.ok && result.report) {
            displayReviewResult(result.report);
        } else {
            showToast('Review not found', 'error');
        }
    } catch (error) {
        console.error('Error loading review:', error);
        showToast('Error loading review', 'error');
    }
}

// Display review results in modal
function displayReviewResult(review) {
    const modal = new bootstrap.Modal(document.getElementById('reviewModal'));
    const content = document.getElementById('review-content');
    
    content.innerHTML = `
        <div class="score-chart">
            <div class="score-item">
                <div class="score-value ${getScoreClass(review.overall_score)}">${review.overall_score.toFixed(1)}</div>
                <div class="score-label">Overall</div>
            </div>
            <div class="score-item">
                <div class="score-value ${getScoreClass(review.readability_score)}">${review.readability_score.toFixed(1)}</div>
                <div class="score-label">Readability</div>
            </div>
            <div class="score-item">
                <div class="score-value ${getScoreClass(review.modularity_score)}">${review.modularity_score.toFixed(1)}</div>
                <div class="score-label">Modularity</div>
            </div>
            <div class="score-item">
                <div class="score-value ${getScoreClass(review.bug_analysis_score)}">${review.bug_analysis_score.toFixed(1)}</div>
                <div class="score-label">Bug Analysis</div>
            </div>
        </div>
        
        ${review.suggestions && review.suggestions.length > 0 ? `
            <h6><i class="fas fa-lightbulb"></i> Improvement Suggestions</h6>
            <div class="mb-3">
                ${review.suggestions.map(suggestion => `
                    <div class="suggestion-item">
                        <i class="fas fa-arrow-right text-warning me-2"></i>
                        ${suggestion}
                    </div>
                `).join('')}
            </div>
        ` : ''}
        
        ${review.detailed_analysis ? `
            <div class="analysis-section">
                <h6><i class="fas fa-search"></i> Detailed Analysis</h6>
                <p class="mb-0">${review.detailed_analysis}</p>
            </div>
        ` : ''}
    `;
    
    modal.show();
}

// Delete file
async function deleteFile(fileId) {
    if (!confirm('Are you sure you want to delete this file and its review?')) {
        return;
    }
    
    try {
        const response = await fetch(`/api/v1/files/${fileId}`, {
            method: 'DELETE'
        });
        
        if (response.ok) {
            showToast('File deleted successfully', 'success');
            loadFiles();
            loadStats();
        } else {
            showToast('Delete failed', 'error');
        }
    } catch (error) {
        console.error('Delete error:', error);
        showToast('Delete failed', 'error');
    }
}

// Refresh files list
function refreshFiles() {
    loadFiles();
    loadStats();
}

// Utility functions
function getScoreClass(score) {
    if (score >= 8) return 'score-excellent';
    if (score >= 6) return 'score-good';
    if (score >= 4) return 'score-average';
    return 'score-poor';
}

function getLanguageFromFilename(filename) {
    const ext = filename.split('.').pop().toLowerCase();
    const languages = {
        'py': 'Python',
        'js': 'JavaScript',
        'ts': 'TypeScript',
        'java': 'Java',
        'cpp': 'C++',
        'c': 'C',
        'cs': 'C#',
        'php': 'PHP',
        'rb': 'Ruby',
        'go': 'Go',
        'rs': 'Rust',
        'swift': 'Swift',
        'kt': 'Kotlin',
        'scala': 'Scala',
        'r': 'R',
        'm': 'MATLAB',
        'sql': 'SQL',
        'html': 'HTML',
        'css': 'CSS',
        'scss': 'SCSS',
        'sass': 'SASS',
        'xml': 'XML',
        'json': 'JSON',
        'yaml': 'YAML',
        'yml': 'YAML',
        'md': 'Markdown',
        'sh': 'Bash',
        'bat': 'Batch',
        'ps1': 'PowerShell'
    };
    return languages[ext] || 'Unknown';
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString();
}

function showLoading(show) {
    const buttons = document.querySelectorAll('button');
    buttons.forEach(btn => {
        if (show) {
            btn.disabled = true;
            if (btn.innerHTML.includes('Upload') || btn.innerHTML.includes('Review')) {
                btn.innerHTML = '<span class="loading-spinner"></span> Processing...';
            }
        } else {
            btn.disabled = false;
            // Reset button text
            if (btn.innerHTML.includes('Processing...')) {
                if (btn.innerHTML.includes('Upload')) {
                    btn.innerHTML = '<i class="fas fa-upload"></i> Upload & Review';
                } else if (btn.innerHTML.includes('Review')) {
                    btn.innerHTML = '<i class="fas fa-play"></i> Review';
                }
            }
        }
    });
}

function showToast(message, type = 'info') {
    const toastContainer = document.querySelector('.toast-container') || createToastContainer();
    
    const toast = document.createElement('div');
    toast.className = `toast align-items-center text-white bg-${type === 'error' ? 'danger' : type === 'warning' ? 'warning' : type === 'success' ? 'success' : 'info'} border-0`;
    toast.setAttribute('role', 'alert');
    toast.innerHTML = `
        <div class="d-flex">
            <div class="toast-body">${message}</div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
        </div>
    `;
    
    toastContainer.appendChild(toast);
    
    const bsToast = new bootstrap.Toast(toast);
    bsToast.show();
    
    // Remove toast element after it's hidden
    toast.addEventListener('hidden.bs.toast', () => {
        toast.remove();
    });
}

function createToastContainer() {
    const container = document.createElement('div');
    container.className = 'toast-container';
    document.body.appendChild(container);
    return container;
}
