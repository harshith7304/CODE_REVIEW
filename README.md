
# Code Review Assistant

A simple, fast, and responsive web-based code review tool powered by FastAPI and Google Gemini LLM.

## Features
- Upload or paste code for instant review
- Auto-detects code language
- Provides plain text feedback (bullet points + detailed suggestions)
- Downloadable review report
- Responsive, clean UI

## Usage
1. Install dependencies:
  ```bash
  pip install -r requirements.txt
  ```
2. Add your Google Gemini API key to a `.env` file:
  ```
  GOOGLE_API_KEY=your-key-here
  ```
3. Start the server:
  ```bash
  python -m uvicorn main:app --host 127.0.0.1 --port 8001
  ```
4. Open [http://localhost:8001/](http://localhost:8001/) in your browser.

## Files
- `main.py`: Production-ready backend (Gemini LLM, no hardcoding)
- `main_full_llm.py`: Alternate backend, same functionality
- `templates/index.html`: Frontend UI
- `requirements.txt`: Python dependencies
- `.env`: API key (not committed)

## Simplicity Over Complexity
- Minimal options, fast feedback
- No language selection needed
- No markdown, no scores—just actionable text

## License
MIT

# macOS/Linux
python3 -m venv venv
source venv/bin/activate


Install the required dependencies:

pip install -r requirements.txt


Set up your environment variables:

Create a .env file in the root of the project and add your OpenAI API key:

OPENAI_API_KEY="your_openai_api_key_here"


The application loads this key from the environment variables.

How to Run the Application

Run the FastAPI app using Uvicorn:

uvicorn main:app --reload


The --reload flag enables hot-reloading, automatically restarting the server when you make changes to the code.

Access the application at http://127.0.0.1:8000.

How to Use

Open your web browser and navigate to http://127.0.0.1:8000.

Use the upload form to select a source code file from your local machine.

Click the Get Review button.

The application will send the file to the OpenAI API and display the review suggestions on the page.

Example Request

URL: http://127.0.0.1:8000/review

Method: POST

Body: multipart/form-data with a single file field named file

Example Response
{
  "review": "The code is generally well-structured. However, consider breaking down the `process_data` function into smaller, more manageable pieces to improve modularity. Also, handle division by zero in the calculator function to prevent runtime errors."
}

Project Structure
.
├── .env              # Environment variables (contains OPENAI_API_KEY)
├── main.py           # FastAPI application logic
├── requirements.txt  # Project dependencies
├── templates/
│   └── index.html    # HTML form for file uploads
└── README.md         # This file

Notes

Never commit .env with your API key to GitHub. Use .gitignore to prevent this.

You can provide a .env.example file with a placeholder key for collaborators.
