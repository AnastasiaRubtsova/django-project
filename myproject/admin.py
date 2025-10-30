from django.contrib import admin
from .models import AdvUser, Ticket, Question, Answer
from .forms import TicketForm

admin.site.register(AdvUser)

class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 1

class QuestionAdmin(admin.ModelAdmin):
    list_display=('text',)
    inlines=[AnswerInline]

class TicketAdmin(admin.ModelAdmin):
    form=TicketForm
    list_display=('number',)

    def save_model(self, request,obj ,form ,change):
         super().save_model(request,obj ,form ,change)
         obj.question_ids=list(form.cleaned_data['questions'].values_list('id',flat=True))
         obj.question_ids=[str(q_id) for q_id in obj.question_ids]
         obj.save()

admin.site.register(Ticket ,TicketAdmin)
admin.site.register(Question ,QuestionAdmin)
