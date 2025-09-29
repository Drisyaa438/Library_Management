from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from .models import Loan, Book
from .tasks import check_overdue_loans



# Loan Signals

# When a Loan is created → reduce available copies and call Celery task
@receiver(post_save, sender=Loan)
def reduce_available_on_create(sender, instance, created, **kwargs):
    if created:
        book = instance.book
        if book.available_copies > 0:
            book.available_copies -= 1
            book.save()
        else:
            raise ValueError("No copies available to borrow")
        
        # Call Celery task for reminder
        check_overdue_loans.delay()


# Before Loan is saved → increase available copies if book returned
@receiver(pre_save, sender=Loan)
def increase_available_on_return(sender, instance, **kwargs):
    if not instance.pk:
        # New loan, ignore
        return

    # Fetch previous version from DB
    previous = Loan.objects.get(pk=instance.pk)
    # If returned_at was None before and now is set → book returned
    if previous.returned_at is None and instance.returned_at is not None:
        book = instance.book
        book.available_copies += 1
        book.save()



# Book Signals

# Before Book is saved → adjust available copies if total_copies changed
@receiver(pre_save, sender=Book)
def adjust_available_on_total_change(sender, instance, **kwargs):
    if not instance.pk:
        # New book, ignore
        return

    previous = Book.objects.get(pk=instance.pk)
    
    # Calculate difference in total copies
    diff = instance.total_copies - previous.total_copies

    # Adjust available copies accordingly, but never negative
    instance.available_copies += diff
    if instance.available_copies < 0:
        instance.available_copies = 0
