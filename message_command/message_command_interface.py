from abc import ABC, abstractmethod

class IMessageCommand(ABC):
    def __init__(self, message, client):
        self.message = message
        self.client = client

    @abstractmethod
    def execute(self):
        pass