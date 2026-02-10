from pydantic import BaseModel

class Product(BaseModel):
   id:int
   price:int
   description:str
