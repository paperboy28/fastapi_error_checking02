from fastapi import FastAPI

app = FastAPI()
@app.get("/bag/books/{book}/{num1}/{num2}")
def school_book(book:str,num1:int,num2:int):
   book_collection = ["Hindi","English","Maths"]
   total = num1 + num2
   if book in book_collection:
      return f"{book} mil gyi{total}"
   else:
      return "nhi mili"