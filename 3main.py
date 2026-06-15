from fastapi import FastAPI

app = FastAPI()

@app.get("/users")    ##http://127.0.0.1:8000/users?name=nana
def get_user(name: str = None):
    return {"name": name}