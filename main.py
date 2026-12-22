from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}

# @app.get("/users")
# async def read_user():
#     return {"users": ["Alice", "Bob", "Charlie"]}

@app.get("/users")
async def read_user(name: str="prkr"):
    return {"user": name}

#multiple query parameters
@app.get("/search")
async def search_items(query: str="prrr", limit: int = 10, offset: int = 0):
    return {"query": query, "limit": limit, "offset": offset}
    