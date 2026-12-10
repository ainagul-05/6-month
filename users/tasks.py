from datetime import timezone

from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import get_user_model

@shared_task
def send_otp_mail(email, code, user_id):
    print("Отправка...")

    send_mail(
        "Регистрация",
        f"Вот ваш одноразовый код: {code} и ваш id: {user_id}",
        settings.EMAIL_HOST_USER,
        [email],
        fail_silently=False,
    )

    print("Отправлено.")
    return "Ok"


@shared_task
def delete_unactive_users():
    from users.models import CustomUser
    deleted = CustomUser.objects.filter(is_active=False).delete()
    return f"Deleted objects: {deleted}"

@shared_task 
def send_holiday_greetings():
    today = timezone.localdate()

    holidays = {
        (1, 1): "С Новым годом!",
        (3, 8): "С Международным женским днем!",
        (5, 1): "С Днем труда!",
        (5, 9): "С Днем Победы!"}

    message = holidays.get((today.month, today.day))

    if not message:
        return "Сегодня нет праздников."

    User = get_user_model()
    clients = User.objects.filter(is_active=True, is_staff=False).exclude(email="")

    sent_count = 0


    for client in clients:

        send_mail(
            subject="Праздничное поздравление!",
            message=f"""

Здравствуйте, {client.get_username()}!{message}
Спасибо, что вы с нами!
Желаем вам счастья, здоровья и успехов!
С уважением,Наша команда.""",

            from_email=settings.DEFAULT_FROM_EMAIL,

            recipient_list=[client.email],

            fail_silently=False,

        )

        sent_count += 1

    return f"Отправлено поздравлений: {sent_count}"


