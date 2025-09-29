import os
from celery import Celery
from celery.schedules import crontab


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'libms.settings')

app = Celery('libms')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()



app.conf.beat_schedule = {
    'check-overdue-loans-daily': {
        'task': 'library.tasks.check_overdue_loans',
        'schedule': crontab(minute=0, hour=0),  # every day at 00:00
    },
}
