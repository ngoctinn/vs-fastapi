from fastapi import APIRouter

from ..services.greeting import get_greeting
from ..schemas import GreetingOut

router = APIRouter()


@router.get("/greet", response_model=GreetingOut)
def greet(name: str = "World"):
    message = get_greeting(name)
    return GreetingOut(message=message)
