from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
   name : str
   age : int
   email : str

@app.post("/user")
def Create_post(user:User):
   return{
      "message":"successful done",
      "user":user
   }

@app.put("/users/{user_id}")
def update_user(user_id:int , user:User):
   return{
      "user_id":user_id,
      "update_data":user
   }