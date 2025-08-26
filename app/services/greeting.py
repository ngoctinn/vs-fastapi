def get_greeting(name: str) -> str:
    return f"Hello, {name}!"


class GreetingService:
    def greet(self, name: str) -> str:
        return get_greeting(name)
