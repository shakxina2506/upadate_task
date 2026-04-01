from django.db import models

class Todo(models.Model):
    task = models.TextField()
    task_description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    complete = models.BooleanField(default=False)
    def __str__(self):
        return self.task
