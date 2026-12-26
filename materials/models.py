# materials/models.py
from django.db import models


class Course(models.Model):
    title = models.CharField(max_length=255, verbose_name='РќР°Р·РІР°РЅРёРµ')
    preview = models.ImageField(
        upload_to='materials/courses/',
        verbose_name='РџСЂРµРІСЊСЋ',
        blank=True,
        null=True,
    )
    description = models.TextField(
        verbose_name='РћРїРёСЃР°РЅРёРµ',
        blank=True,
        null=True,
    )

    class Meta:
        verbose_name = 'РљСѓСЂСЃ'
        verbose_name_plural = 'РљСѓСЂСЃС‹'

    def __str__(self):
        return self.title


class Lesson(models.Model):
    title = models.CharField(max_length=255, verbose_name='РќР°Р·РІР°РЅРёРµ')
    description = models.TextField(
        verbose_name='РћРїРёСЃР°РЅРёРµ',
        blank=True,
        null=True,
    )
    preview = models.ImageField(
        upload_to='materials/lessons/',
        verbose_name='РџСЂРµРІСЊСЋ',
        blank=True,
        null=True,
    )
    video_url = models.URLField(
        verbose_name='РЎСЃС‹Р»РєР° РЅР° РІРёРґРµРѕ',
        blank=True,
        null=True,
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='lessons',
        verbose_name='РљСѓСЂСЃ',
    )

    class Meta:
        verbose_name = 'РЈСЂРѕРє'
        verbose_name_plural = 'РЈСЂРѕРєРё'

    def __str__(self):
        return self.title
