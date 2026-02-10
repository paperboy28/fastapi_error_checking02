from typing import Optional
from fastapi import FastAPI

app = FastAPI(
   title="adi"
)

@app.get("/search")
def search(category:Optional[str]=None):
   return{"category":category}

@app.get("/home")
def home(
   category:Optional[str]=None,
   price:Optional[str]=None
):
   return{
      "category":category,
      "price":price
   }

@app.get("/myself")
def self(
   age : int,
   name : Optional[str]= int
):
   return{
      "age":age,
      "name":name
   }