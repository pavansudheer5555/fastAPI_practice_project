from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
 
app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def calculator(request: Request):
    return templates.TemplateResponse("calculator.html", {"request": request, "result": None})

@app.post("/", response_class=HTMLResponse)
async def calculate(request: Request, num1: float = Form(...), num2: float = Form(...), operation: str = Form(...)):
    result = None
    if operation == "addition":
        result = num1 + num2
    elif operation == "subtraction":
        result = num1 - num2
    elif operation == "multiplication":
        result = num1 * num2
    elif operation == "division":
        result = num1 / num2 if num2 != 0 else "Cannot divide by zero"

    return templates.TemplateResponse("calculator.html", {
        "request": request,
        "result": result,
        "num1": num1,
        "num2": num2,
        "operation": operation
    })
 