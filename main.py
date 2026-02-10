from fastapi import FastAPI
from model import Product
app = FastAPI(title="new ")

@app.get("/app")
def greet():
   return " hello adi how are you ?"

Products = [
   Product(id=1,price=200,description="shoes is best"),
   Product(id=2,price=200,description="shoes is best"),
   Product(id=3,price=200,description="shoes is best"),
   Product(id=4,price=200,description="shoes is best"),
   Product(id=5,price=200,description="shoes is best")

]

@app.get("/Product")
def product_get():
  return Products

@app.get("/products/{id}")
def product_with_id(id:int):
   for product in Products:
    if Product.id == id:
      return product
    

    
   return "product does not found "