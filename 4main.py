from fastapi import FastAPI

app = FastAPI()


@app.get("/users")   #http://127.0.0.1:8000/users?name=nana&price=20 
def get_user(name: str = None , price: int=0):
    return {"name": name, "price":price}