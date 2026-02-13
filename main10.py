from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/users/{id}")
def see_user(id: int):
    if id == 1:
        return {
            "message": "hello new user"
        }
    else:
        raise HTTPException(status_code=404, detail="User not found")