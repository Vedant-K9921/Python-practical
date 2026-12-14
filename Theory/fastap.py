# pip install "fastapi[standard]"
from fastapi import FastAPI
from pydantic import BaseModel

# 1. Create the FastAPI instance
app = FastAPI()


# 2. Define a data model for request bodies
class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True


# 3. Root GET endpoint
@app.get("/")
def read_root():
    return {"message": "Hello, World!"}


# 4. GET endpoint with path and query parameters
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "query": q}


# 5. POST endpoint accepting a JSON payload
@app.post("/items/")
def create_item(item: Item):
    return {"status": "created", "item": item}
# fastapi dev main.py
