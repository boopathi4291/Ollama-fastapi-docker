from fastapi import FastAPI, Body
from ollama import Client

app = FastAPI()
client = Client(
    host="http://localhost:11434"
)


@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/menu")
async def get_menu():
    menu = ["Spaghetti", "Tacos", "Sushi", "Burger", "Salad"]
    return {"menu": menu}

@app.post("/chat")
async def chat(
    message: str = Body(..., description="The message to send to the model")
):
    response = client.chat(
        model="gemma:2b",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": message}
        ]
    )
    return {"response": response.message.content}