from pydantic import BaseModel


class GreetingOut(BaseModel):
    message: str
