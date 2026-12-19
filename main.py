from typing import List, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Inventory & Task Management API",
    description=(
        "High-performance REST API built with FastAPI for real-time resource"
        " tracking."
    ),
    version="1.0.0",
)

class Item(BaseModel):
  id: int
  name: str
  category: str
  quantity: int
  price: float
  in_stock: bool = True

inventory_db: List[Item] = [
    Item(
        id=1,
        name="Cloud Server Instance",
        category="Infrastructure",
        quantity=10,
        price=49.99,
    ),
    Item(
        id=2,
        name="SSL Security Certificate",
        category="Security",
        quantity=25,
        price=19.99,
    ),
    Item(
      …
