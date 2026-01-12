from abc import ABC, abstractmethod

class INotificationService(ABC):
    @abstractmethod
    def send_notification(self, recipient: str, message: str) -> None: pass
    @abstractmethod
    def log_event(self, event_type: str, details: str) -> None: pass
    @abstractmethod
    def subscribe(self, user_id: str) -> None: pass
    @abstractmethod
    def unsubscribe(self, user_id: str) -> None: pass
    @abstractmethod
    def broadcast(self, message: str) -> None: pass