from django.db import models


class NutzenOption(models.Model):
    key = models.CharField(max_length=50, unique=True)
    label = models.CharField(max_length=100)

    class Meta:
        verbose_name = 'Nutzen-Option'
        verbose_name_plural = 'Nutzen-Optionen'
        ordering = ['label']

    def __str__(self):
        return self.label


class NutzungsberechtigtOption(models.Model):
    key = models.CharField(max_length=50, unique=True)
    label = models.CharField(max_length=100)

    class Meta:
        verbose_name = 'Nutzungsberechtigt-Option'
        verbose_name_plural = 'Nutzungsberechtigt-Optionen'
        ordering = ['label']

    def __str__(self):
        return self.label


class Software(models.Model):
    name = models.CharField(max_length=200, verbose_name='Name')
    hersteller = models.CharField(max_length=200, verbose_name='Hersteller')
    beschreibung = models.TextField(verbose_name='Beschreibung')
    nutzen = models.ManyToManyField(
        NutzenOption,
        blank=True,
        verbose_name='Nutzen',
    )
    nutzungsberechtigt = models.ManyToManyField(
        NutzungsberechtigtOption,
        blank=True,
        verbose_name='Nutzungsberechtigt',
    )
    link = models.URLField(blank=True, verbose_name='Link')
    support = models.CharField(max_length=300, blank=True, verbose_name='Support')

    class Meta:
        verbose_name = 'Software'
        verbose_name_plural = 'Software'
        ordering = ['name']

    def __str__(self):
        return self.name


class ProductRequest(models.Model):
    name = models.CharField(
        max_length=200, unique=True, verbose_name='Produktname'
    )
    anzahl = models.PositiveIntegerField(default=1, verbose_name='Anzahl Anfragen')
    zuletzt_angefragt = models.DateTimeField(
        auto_now=True, verbose_name='Zuletzt angefragt'
    )

    class Meta:
        verbose_name = 'Produktanfrage'
        verbose_name_plural = 'Produktanfragen'
        ordering = ['-anzahl']

    def __str__(self):
        return f'{self.name} ({self.anzahl}×)'
