from django.contrib.auth.models import AbstractUser
from django.db import models
import uuid

class AdvUser(AbstractUser):
    email = models.EmailField(
        max_length=255,
        unique=True)
    avatar = models.ImageField(upload_to='avatars/', verbose_name='Аватар', blank=True, null=True)

class Ticket(models.Model):
    number = models.PositiveIntegerField(unique=True)
    question_ids = models.JSONField(default=list)

    def __str__(self):
        return f"Ticket {self.number}"

class Question(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    text = models.TextField()
    image = models.ImageField(upload_to='questions/', verbose_name='Изображение', blank=True, null=True)

    def __str__(self):
        return self.text

class Answer(models.Model):
    question = models.ForeignKey(Question, related_name='answers', on_delete=models.CASCADE)
    text = models.CharField(max_length=300)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.text

class TestResult(models.Model):
    user = models.ForeignKey(AdvUser, on_delete=models.CASCADE, related_name='test_results')
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE)
    questions_count = models.IntegerField()
    correct_answers_count = models.IntegerField()
    date_taken = models.DateTimeField(auto_now_add=True)

    def score_percentage(self):
        return (self.correct_answers_count / self.questions_count) * 100

    def __str__(self):
        return f"{self.user.username} - Билет {self.ticket.number} - {self.score_percentage():.2f}%"
