from fastapi import FastAPI

app = FastAPI()

@app.get("/users/{user_id}") ##http://127.0.0.1:8000/users/20
def get_user(user_id: int):
    return {"user_id": user_id}