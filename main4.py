from fastapi import FastAPI
import random

app = FastAPI()

secret_number = random.randint(2,20)

@app.get("/game/guess")
def guess_number(your_age:str):
   if your_age < secret_number :
      return{
         "your number is less"
         "your_age":your_age,
         "secret_number":secret_number-guess_number
      }

   elif your_age > secret_number:
        return {
            "message": "Bada socha hai! Chhota number socho!",
            "hint": "Try a smaller number", 
            "your_guess": your_age,
            "difference": your_age - secret_number
        }
   else:
        return {
            "message": "🎉 WAH! Sahi jawab! 🎉",
            "your_guess": your_age,
            "secret_number": secret_number,
            "prize": "Gold Medal 🏅"
        }
