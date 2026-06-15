from fastapi import FastAPI


app = FastAPI()

@app.get("/")  #http://127.0.0.1:8000
def Home():
    
    return {"message": "welcome fastapi"}

@app.get("/about")  #http://127.0.0.1:8000/about
def about():

    return{"about:" "the mesaage if for"}

@app.get("/feedback")  #http://127.0.0.1:8000/feedback
def feedback():

    return{"about:" "Sir waht is your suggestion today"}

@app.get("/screening")   #http://127.0.0.1:8000/screening
def screening():

    return{"about:" "what you want to serach ---->"}


