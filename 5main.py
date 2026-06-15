from fastapi import FastAPI

app = FastAPI()


@app.post("/crate_users")   #http://127.0.0.1:8000/docs , to test api "swager"
def get_user(name: str, age: int, collage:str ,semester:int):
    return {"message":"user crated",
            "data":{
                "name":name,
                "age":age,
                "collage":collage,
                "semester":semester
            }}
            