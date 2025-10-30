from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.db import models
from .models import Ticket, Question, TestResult, AdvUser
from .forms import CreationUser, AvatarUploadForm

class BBLoginView(LoginView):
    template_name = 'login.html'

    def get_success_url(self):
        return reverse_lazy('home')

class BBLogoutView(LoginRequiredMixin, LogoutView):
    next_page = reverse_lazy('home')

class HomeTemplateView(View):
    template_name = 'index.html'

    def get(self, request):
        tickets = Ticket.objects.all()
        return render(request, self.template_name, {'tickets': tickets})

class RegisterUserView(View):
    form_class = CreationUser
    template_name = 'register.html'

    def get(self, request):
        form = self.form_class()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = self.form_class(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('login')
        return render(request, self.template_name, {'form': form})

class ProfileView(LoginRequiredMixin, View):
    template_name = 'profile.html'

    def get(self, request):
        all_test_results = TestResult.objects.filter(user=request.user)

        total_tests = all_test_results.count()
        passed_tests = all_test_results.filter(correct_answers_count__gte=models.F('questions_count') - 2).count()
        average_score = all_test_results.aggregate(avg_score=models.Avg(
            models.F('correct_answers_count') * 100.0 / models.F('questions_count')
        ))['avg_score'] or 0

        test_results = all_test_results.order_by('-date_taken')[:10]
        avatar_form = AvatarUploadForm(instance=request.user)

        context = {
            'total_tests': total_tests,
            'passed_tests': passed_tests,
            'average_score': round(average_score, 2),
            'test_results': test_results,
            'avatar_form': avatar_form,
        }
        return render(request, self.template_name, context)

    def post(self, request):
        avatar_form = AvatarUploadForm(request.POST, request.FILES, instance=request.user)
        if avatar_form.is_valid():
            avatar_form.save()
            return redirect('profile')  # Перенаправление на страницу профиля после успешной загрузки
        # Если форма не валидна, возвращаем на страницу профиля с ошибками
        return render(request, self.template_name, {'avatar_form': avatar_form})

class ExamView(View):
    template_name = 'exam.html'

    def get(self, request, ticket_number):
        ticket = Ticket.objects.get(number=ticket_number)
        questions = Question.objects.filter(id__in=ticket.question_ids)
        return render(request, self.template_name, {'ticket': ticket, 'questions': questions})

class ResultView(View):
    template_name = 'result.html'

    def post(self, request):
        ticket_number = request.POST.get('ticket_number')
        ticket = Ticket.objects.get(number=ticket_number)
        questions_count = len(ticket.question_ids)
        correct_answers_count = self.calculate_correct_answers(request, ticket)

        if request.user.is_authenticated:
            TestResult.objects.create(
                user=request.user,
                ticket=ticket,
                questions_count=questions_count,
                correct_answers_count=correct_answers_count
            )

        return render(request, self.template_name, {
            'ticket': ticket,
            'questions_count': questions_count,
            'correct_answers_count': correct_answers_count,
        })

    def calculate_correct_answers(self, request, ticket):
        correct_count = 0
        for question_id in ticket.question_ids:
            question = Question.objects.get(id=question_id)
            correct_answer = question.answers.filter(is_correct=True).first()
            user_answer_id = request.POST.get(f'question_{question.id}')
            if user_answer_id and str(correct_answer.id) == user_answer_id:
                correct_count += 1
        return correct_count
