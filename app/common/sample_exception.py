# Sample Custom Exceptions

class SampleException(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)

class SampleNotFoundException(Exception):
    def __init__(self, id: int):
        self.message = f"Sample with id {id} not found"
        super().__init__(self.message)
