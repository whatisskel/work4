from interfaces.i_notification_service import INotificationService

class EmailNotificationService(INotificationService):
    def send_notification(self, recipient: str, message: str) -> None:
        print(f"\n--- EMAIL TO {recipient} ---")
        print(f"Body: {message}")
        print("--------------------------\n")

    def log_event(self, event_type: str, details: str) -> None:
        print(f"[LOG] {event_type}: {details}")

    def subscribe(self, user_id: str) -> None:
        print(f"User {user_id} subscribed.")

    def unsubscribe(self, user_id: str) -> None: pass
    def broadcast(self, message: str) -> None: pass