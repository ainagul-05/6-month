from celery import shared_task
from time import sleep


@shared_task
def download():
    print("started...")
    sleep(15)
    # raise ValueError
    print("stop.")
    return "OK"
