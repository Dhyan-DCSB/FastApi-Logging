from fastapi import FastAPI, Request
from core.log_config import logger
from core.errors import validation_exception_handler
from fastapi.exceptions import RequestValidationError

app = FastAPI(
    title="My FastAPI Application",
    version="1.0.0",
    description="This is a sample FastAPI application.",
)

data = {"id": 1, "name": "More Data", "value": 7}

app.add_exception_handler(RequestValidationError, validation_exception_handler)


@app.get("/")
async def read_root(request: Request):
    logger.info(request.url_for("read_root"))
    return data


@app.get("/single_item/{id}")
async def get_single_item(id: int, request: Request):
    logger.info(request.url_for("get_single_item", id=id))
    logger.debug(f"Current data state: {data}")
    if id != data["id"]:
        return {"error": "Item not found"}
    return data


@app.post("/items/")
async def create_item(item: dict):
    return {"item": item}


@app.put("/update_data/{item_value}")
async def update_data(item_value: int, new_value: int):
    if item_value != data["value"]:
        return {"error": "Item not found"}
    data["value"] = new_value
    return {"message": "Data updated successfully", "data": data}


@app.delete("/delete_data/{item_value}")
async def delete_data(item_value: int):
    if item_value != data["value"]:
        return {"error": "Item not found"}
    data.clear()
    return {"message": "Data deleted successfully"}
