# Code Review Assistant

An automated code review tool that uses Google Gemini AI to analyze code for readability, modularity, and potential bugs. This application provides a web-based dashboard for uploading code files and viewing detailed review reports.

## Features

- **Automated Code Analysis**: Uses Google Gemini AI to analyze code quality
- **Multiple File Format Support**: Supports 25+ programming languages
- **Web Dashboard**: Modern, responsive interface for file upload and report viewing
- **Structured Scoring**: Provides scores for readability, modularity, and bug analysis
- **Detailed Suggestions**: AI-powered improvement recommendations
- **File Management**: Upload, review, and delete code files
- **Statistics Dashboard**: Track review metrics and language distribution

## Tech Stack

- **Backend**: FastAPI (Python)
- **Database**: SQLAlchemy with SQLite/PostgreSQL support
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **LLM Integration**: Google Gemini AI models
- **File Handling**: Multi-part file upload support

## Project Structure

```
code_review_assistant/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── database.py             # Database models and configuration
│   ├── models.py               # Pydantic models for API
│   ├── services/
│   │   ├── __init__.py
│   │   └── llm_service.py      # LLM integration service
│   └── routers/
│       ├── __init__.py
│       ├── code_review.py      # Code review API endpoints
│       └── dashboard.py        # Dashboard API endpoints
├── templates/
│   └── dashboard.html          # Main dashboard template
├── static/
│   ├── css/
│   │   └── dashboard.css       # Custom dashboard styles
│   └── js/
│       └── dashboard.js        # Dashboard functionality
├── requirements.txt            # Python dependencies
├── env.example                # Environment variables template
└── README.md                  # This file
```

## Setup Instructions

### 1. Prerequisites

- Python 3.8 or higher
- Gemini API key (for Google Gemini)
- Git (optional, for cloning)

### 2. Installation

1. **Clone the repository** (or download the files):
   ```bash
   git clone <repository-url>
   cd code_review_assistant
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   ```bash
   cp env.example .env
   ```
   
   Edit `.env` file and add your Gemini API key:
   ```
   GEMINI_API_KEY=your_actual_api_key_here
   GEMINI_MODEL=gemini-2.0-flash
   DATABASE_URL=sqlite:///./code_review.db
   ```

### 3. Running the Application

1. **Start the server**:
   ```bash
   python -m app.main
   ```
   
   Or using uvicorn directly:
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

2. **Access the application**:
   - Open your browser and go to `http://localhost:8000`
   - The dashboard will be available at the root URL

## Usage Guide

### Uploading Files

1. **File Upload**: Click "Choose a code file" and select your code file, or drag and drop it onto the upload area
2. **Direct Code Input**: Paste code directly into the text area and provide a filename
3. **Automatic Review**: The system will automatically start analyzing your code after upload

### Viewing Results

1. **Dashboard Overview**: View statistics about your uploaded files and reviews
2. **File List**: See all uploaded files with their review status
3. **Detailed Review**: Click "View Review" to see detailed analysis including:
   - Overall score (0-10)
   - Readability score (0-10)
   - Modularity score (0-10)
   - Bug analysis score (0-10)
   - Improvement suggestions
   - Detailed analysis text

### Supported Languages

The system automatically detects programming languages from file extensions:

- **Web**: HTML, CSS, SCSS, SASS, JavaScript, TypeScript
- **Backend**: Python, Java, C++, C, C#, PHP, Ruby, Go, Rust, Swift, Kotlin, Scala
- **Data**: R, MATLAB, SQL
- **Scripts**: Bash, PowerShell, Batch
- **Config**: JSON, YAML, XML
- **Documentation**: Markdown

## API Endpoints

### Code Review Endpoints

- `POST /api/v1/upload` - Upload a code file
- `POST /api/v1/review` - Review code content directly
- `POST /api/v1/review/{file_id}` - Review an uploaded file
- `GET /api/v1/reports` - Get all review reports

### Dashboard Endpoints

- `GET /api/v1/files` - Get all uploaded files
- `GET /api/v1/files/{file_id}` - Get file details and review
- `DELETE /api/v1/files/{file_id}` - Delete a file
- `GET /api/v1/stats` - Get dashboard statistics

### Health Check

- `GET /health` - Application health status

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `GEMINI_API_KEY` | Your Gemini API key | Required |
| `GEMINI_MODEL` | Gemini model to use | `gemini-2.0-flash` |
| `DATABASE_URL` | Database connection string | `sqlite:///./code_review.db` |
| `HOST` | Server host | `0.0.0.0` |
| `PORT` | Server port | `8000` |
| `DEBUG` | Debug mode | `True` |

### Database Configuration

By default, the application uses SQLite for simplicity. For production, you can configure PostgreSQL:

```bash
DATABASE_URL=postgresql://username:password@localhost/code_review_db
```

## LLM Integration Details

### Analysis Prompt Structure

The system uses a structured prompt to ensure consistent analysis:

```
Review this code for readability, modularity, and potential bugs, then provide improvement suggestions.

Focus on:
1. Code readability (naming conventions, comments, structure)
2. Modularity (function/class design, separation of concerns)
3. Potential bugs (logic errors, edge cases, error handling)
4. Best practices (performance, security, maintainability)
```

### Response Format

The LLM returns structured JSON responses with:
- Numerical scores (0-10) for different aspects
- Specific improvement suggestions
- Detailed analysis text

## Demo Scenarios

### Scenario 1: Python Code Review
1. Upload a Python file with some code quality issues
2. View the automated analysis and suggestions
3. See how the system identifies readability and modularity issues

### Scenario 2: JavaScript Code Review
1. Paste JavaScript code directly into the interface
2. Observe how the system detects potential bugs
3. Review the specific improvement recommendations

### Scenario 3: Multi-file Project
1. Upload multiple files in different languages
2. Use the dashboard to track all reviews
3. Analyze the statistics and language distribution

## Troubleshooting

### Common Issues

1. **Gemini API Key Error**:
   - Ensure your API key is correctly set in the `.env` file
   - Verify the key has access to Gemini API
   - Check that the key has sufficient quota for the Gemini model

2. **File Upload Issues**:
   - Check file size limits (default: reasonable for most code files)
   - Ensure the file extension is supported
   - Verify the file contains valid text content

3. **Database Issues**:
   - For SQLite: Ensure write permissions in the application directory
   - For PostgreSQL: Verify connection string and database exists

4. **Port Already in Use**:
   - Change the PORT in `.env` file
   - Or stop other services using port 8000

### Performance Considerations

- **Large Files**: Very large code files may hit token limits
- **API Rate Limits**: Google Gemini has rate limits; check quota and usage limits for heavy usage
- **Database**: SQLite is fine for development; use PostgreSQL for production

## Development

### Adding New Features

1. **New API Endpoints**: Add to `app/routers/`
2. **Database Changes**: Modify models in `app/database.py`
3. **Frontend Changes**: Update templates and static files
4. **LLM Improvements**: Enhance prompts in `app/services/llm_service.py`

### Testing

Run the application and test with various code samples:
- Simple functions
- Complex classes
- Files with potential bugs
- Different programming languages

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## Support

For support or questions:
1. Check the troubleshooting section
2. Review the API documentation at `/docs` when running the server
3. Open an issue in the repository
