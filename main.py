from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from services.llm_client import roast_code

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/roast", response_class=HTMLResponse)
def roast(
    request: Request,
    code: str = Form(...),
    language: str = Form(...)
):
    print("RAW CODE:", repr(code))
    print("CODE LENGTH:", len(code))
    print("LANGUAGE:", language)

    result = roast_code(code, language)

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "result": result,
            "code": code
        }
    )
