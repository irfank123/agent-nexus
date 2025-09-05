from app.core.celery_app import celery_app
import time

@celery_app.task(acks_late=True)
def example_task(word: str) -> str:
    """
    An example task that returns a word after a short delay.
    """
    time.sleep(5)
    return f"test task returns {word}"
