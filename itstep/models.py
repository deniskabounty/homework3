from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator
from django.utils.translation import gettext_lazy as _
from django.core.exceptions import ValidationError

phone_validator = RegexValidator(
    regex=r"^\+?[0-9\s\-()]{7,20}$",
    message=_("Введите корректный номер телефона")
)

class Teacher(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,related_name="teacher_profile",verbose_name=_("Пользователь"))
    first_name = models.CharField(_("Имя"), max_length=150)
    last_name  = models.CharField(_("Фамилия"), max_length=150)
    email      = models.EmailField(_("Почта"), unique=True)
    phone      = models.CharField(_("Телефон"), max_length=32, validators=[phone_validator])
    date_of_birth = models.DateField(_("Дата рождения"))

    class Meta:
        verbose_name = _("Преподаватель")
        verbose_name_plural = _("Преподаватели")
        ordering = ["last_name", "first_name"]

    def __str__(self):
        return f"{self.last_name} {self.first_name}"


class Course(models.Model):
    name = models.CharField(_("НАзваие"), max_length=200)
    description = models.TextField(_("Описание"), blank=True)
    teacher = models.ForeignKey(Teacher,on_delete=models.PROTECT,related_name="courses",verbose_name=_("Преподаватель"))
    start = models.DateField(_("Начало курса"))
    end   = models.DateField(_("Конец курса"))

    class Meta:
        verbose_name = _("Курс")
        verbose_name_plural = _("Курсы")
        ordering = ["-start", "name"]

    def clean(self):
        if self.end and self.start and self.end < self.start:
            raise ValidationError({"end": _("Дата окончания не может быть раньше даты начала")})

    def __str__(self):
        return self.name


class Student(models.Model):
    first_name = models.CharField(_("Имя"), max_length=150)
    last_name  = models.CharField(_("Фамилия"), max_length=150)
    email      = models.EmailField(_("Почта"), unique=True)
    phone      = models.CharField(_("Телефон"), max_length=32, validators=[phone_validator])
    url        = models.URLField(_("Ссылка на соцсеть"), blank=True)
    date_of_birth = models.DateField(_("Дата рождения"))
    courses = models.ManyToManyField(Course,related_name="students",verbose_name=_("Курсы"),blank=True,)

    class Meta:
        verbose_name = _("Студент")
        verbose_name_plural = _("Студенты")
        ordering = ["last_name", "first_name"]

    def __str__(self):
        return f"{self.last_name} {self.first_name}"
