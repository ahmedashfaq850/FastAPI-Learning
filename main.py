from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def hello():
    return {"message": "Hello World"}



@app.get("/{name}")
def hello_name(name: str):
    return {"message": f"hello {name}"}