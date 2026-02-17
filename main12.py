from fastapi import FastAPI , HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

Data_base_created = []
user_id_counter = 1

class UserCreate(BaseModel):
   name : str
   gmail : str
   password : str

class UserResponse(BaseModel):
   id : int
   name : str
   gmail : str

class UserUpdate(BaseModel):
   name : Optional[str] = None
   gmail : Optional[str] = None
   password : Optional[str] = None


@app.post("/users",response_model=UserResponse,status_code=201)
def create_user(user:UserCreate):
   global user_id_counter

   for i in Data_base_created:
      if i["gmail"] == user.gmail:
         raise HTTPException(status_code=400 , detail="Gmail already exists")
   new_user = {
      "id":user_id_counter,
      "name":user.name,
      "gmail":user.gmail,
      "password":user.password
   }

   Data_base_created.append(new_user)
   user_id_counter += 1

   return new_user 


@app.get("/users/{id}",response_model=UserResponse)
def get_user(id:int):
   for user in Data_base_created:
      if user["id"] == id:
         return user
   raise HTTPException(status_code=404 , detail="User not found")

@app.put("/user/{id}",response_model=UserResponse)
def update_User(id:int,user:UserCreate):
   for i in Data_base_created:
      if i["id"] == id:
         i["name"] = user.name
         i["email"] = user.gmail
         i["password"] = user.password
         
         return i 
   raise HTTPException(status_code=404 , detail= "user not found")

@app.patch("/users/{id}",response_model=UserResponse)
def partial_update_user(id:int,user:UserUpdate):

   for i in Data_base_created:
      if i["id"] == id :

         if user.name is not None:
            i["name"] = user.name

         if user.gmail is not None:
            i["gmail"] = user.gmail
         
         if user.password is not None:
            i["password"] = user.password
         
         return i
   raise HTTPException(status_code=404 , detail="User not found")
               

@app.delete("/users/{id}")
def delete_user(id:int):

   for i in Data_base_created:
      if i["id"] == id:
         Data_base_created.remove(i)
         return{"message":"User remove successfully"}
   raise HTTPException(status_code=404 , detail= "User not found")