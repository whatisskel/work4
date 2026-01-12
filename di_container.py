from repositories.repo_memory import InMemoryOrderRepository
from services.service_email_notification import EmailNotificationService
from services.service_logistics import LogisticsService
from services.manager_transport import TransportManager

class DIContainer:
    def __init__(self):
        self._repo = None
        self._notifier = None
        self._logistics = None
        self._manager = None

    def get_repository(self):
        if not self._repo:
            self._repo = InMemoryOrderRepository()
        return self._repo

    def get_notifier(self):
        if not self._notifier:
            self._notifier = EmailNotificationService()
        return self._notifier
        
    def get_logistics(self):
        if not self._logistics:
            self._logistics = LogisticsService()
        return self._logistics

    def get_transport_manager(self):
        if not self._manager:
            self._manager = TransportManager(
                repo=self.get_repository(),
                notifier=self.get_notifier(),
                logistics_service=self.get_logistics()
            )
        return self._manager