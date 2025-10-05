from typing import Optional
from pydantic import BaseModel

# -------------- Step 3: Pydantic Model -------------
# 1 - Base Model
class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None


# 2 - Model ขาเข้า (ขาสร้าง)
class ItemCreate(Item):
    pass


# 3- Model ขาออก (ขาออก)
class ItemResponse(Item):
    id: int

    # ทำการเชื่อมเข้ากับ
    class Config:
        from_attributes = True