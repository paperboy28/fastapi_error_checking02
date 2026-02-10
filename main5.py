from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Home Page"}

@app.get("/profile")
def profile():
    return {"name": "Aditya", "role": "Backend Learner"}

@app.post("/login")
def login():
    return {"status": "Login successful"}
