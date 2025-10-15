import os
from dotenv import load_dotenv
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
import google.generativeai as genai

# Load .env for local development
load_dotenv()
GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GEMINI_API_KEY:
    raise RuntimeError("GOOGLE_API_KEY environment variable not set. Add it to your .env file.")
GEMINI_MODEL = "gemini-1.5-flash"
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel(GEMINI_MODEL)

app = FastAPI()

if not os.path.exists("templates"):
    os.makedirs("templates")
app.mount("/templates", StaticFiles(directory="templates"), name="templates")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    try:
        with open("templates/index.html", encoding="utf-8") as f:
            return HTMLResponse(content=f.read(), status_code=200)
    except FileNotFoundError:
        return HTMLResponse(content="<h1>HTML form not found. Please create templates/index.html</h1>", status_code=404)

@app.post("/review")
async def review_code(request: Request):
    data = await request.json()
    code = data.get("code", "")
    if not code:
        raise HTTPException(status_code=400, detail="No code provided.")

    try:
        data = await request.json()
        code = data.get("code", "")
        if not code:
            raise HTTPException(status_code=400, detail="No code provided.")

        prompt = (
            "You are an expert code reviewer. Review the following code for readability, modularity, and potential bugs. "
            "List 3-5 critical issues as bullet points, then provide a detailed analysis and improvement suggestions. "
            "Respond in plain text, no markdown, no formatting.\n\nCode:\n" + code
        )

        try:
            result = model.generate_content(prompt)
        except Exception as api_err:
            # Surface the API error message up to the client
            raise HTTPException(status_code=500, detail=f"Gemini API error: {str(api_err)}")

        review_text = getattr(result, "text", None) or "No review generated."
        return JSONResponse(content={"review": review_text})
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
