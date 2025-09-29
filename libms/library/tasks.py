from celery import shared_task
from django.utils import timezone
from .models import Loan

@shared_task
def check_overdue_loans():
    today = timezone.now()
    overdue_loans = Loan.objects.filter(returned_at__isnull=True)
    for loan in overdue_loans:
        print(f"Reminder: {loan.user.username}, please return '{loan.book.title}' borrowed on {loan.borrowed_at.date()}")
