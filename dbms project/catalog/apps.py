from django.apps import AppConfig
from django.utils import timezone


class CatalogConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'catalog'

    def ready(self):
        try:
            from .models import BorrowRecord
            from accounts.models import Notification
            overdue = BorrowRecord.objects.filter(return_date__isnull=True)
            for br in overdue:
                if (timezone.now().date() - br.borrow_date).days > 20:
                    Notification.objects.get_or_create(
                        member=br.member,
                        message=f"Overdue: {br.book.title} borrowed on {br.borrow_date}",
                        is_read=False,
                    )
        except Exception:
            # Tables may not be ready during migration/startup
            pass
