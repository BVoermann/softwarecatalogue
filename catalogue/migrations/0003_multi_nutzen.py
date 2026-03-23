from django.db import migrations, models
import django.db.models.deletion

NUTZEN_CHOICES = [
    ('lehre', 'Lehre'),
    ('forschung', 'Forschung'),
    ('verwaltung', 'Verwaltung'),
    ('kommunikation', 'Kommunikation'),
    ('entwicklung', 'Softwareentwicklung'),
    ('analyse', 'Analyse & Statistik'),
    ('collaboration', 'Zusammenarbeit'),
    ('sonstiges', 'Sonstiges'),
]

NUTZUNGSBERECHTIGT_CHOICES = [
    ('alle', 'Alle'),
    ('studierende', 'Studierende'),
    ('lehrende', 'Lehrende'),
    ('mitarbeiter', 'Mitarbeiter/innen'),
    ('studierende_lehrende', 'Studierende & Lehrende'),
    ('lehrende_mitarbeiter', 'Lehrende & Mitarbeiter/innen'),
]


def populate_options(apps, schema_editor):
    NutzenOption = apps.get_model('catalogue', 'NutzenOption')
    NutzungsberechtigtOption = apps.get_model('catalogue', 'NutzungsberechtigtOption')
    for key, label in NUTZEN_CHOICES:
        NutzenOption.objects.create(key=key, label=label)
    for key, label in NUTZUNGSBERECHTIGT_CHOICES:
        NutzungsberechtigtOption.objects.create(key=key, label=label)


def migrate_software_data(apps, schema_editor):
    """Copy existing single-value CharField data into the new M2M fields."""
    Software = apps.get_model('catalogue', 'Software')
    NutzenOption = apps.get_model('catalogue', 'NutzenOption')
    NutzungsberechtigtOption = apps.get_model('catalogue', 'NutzungsberechtigtOption')

    for sw in Software.objects.all():
        if sw.nutzen_old:
            try:
                opt = NutzenOption.objects.get(key=sw.nutzen_old)
                sw.nutzen_new.add(opt)
            except NutzenOption.DoesNotExist:
                pass
        if sw.nutzungsberechtigt_old:
            try:
                opt = NutzungsberechtigtOption.objects.get(key=sw.nutzungsberechtigt_old)
                sw.nutzungsberechtigt_new.add(opt)
            except NutzungsberechtigtOption.DoesNotExist:
                pass


class Migration(migrations.Migration):

    dependencies = [
        ('catalogue', '0002_initial_data'),
    ]

    operations = [
        # 1. Create the two option models
        migrations.CreateModel(
            name='NutzenOption',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('key', models.CharField(max_length=50, unique=True)),
                ('label', models.CharField(max_length=100)),
            ],
            options={
                'verbose_name': 'Nutzen-Option',
                'verbose_name_plural': 'Nutzen-Optionen',
                'ordering': ['label'],
            },
        ),
        migrations.CreateModel(
            name='NutzungsberechtigtOption',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('key', models.CharField(max_length=50, unique=True)),
                ('label', models.CharField(max_length=100)),
            ],
            options={
                'verbose_name': 'Nutzungsberechtigt-Option',
                'verbose_name_plural': 'Nutzungsberechtigt-Optionen',
                'ordering': ['label'],
            },
        ),

        # 2. Populate options from hardcoded choices
        migrations.RunPython(populate_options, migrations.RunPython.noop),

        # 3. Rename existing CharField fields so we can read them during data migration
        migrations.RenameField('Software', 'nutzen', 'nutzen_old'),
        migrations.RenameField('Software', 'nutzungsberechtigt', 'nutzungsberechtigt_old'),

        # 4. Add the new M2M fields (with temp names to avoid clash)
        migrations.AddField(
            model_name='software',
            name='nutzen_new',
            field=models.ManyToManyField(
                blank=True,
                to='catalogue.NutzenOption',
                verbose_name='Nutzen',
            ),
        ),
        migrations.AddField(
            model_name='software',
            name='nutzungsberechtigt_new',
            field=models.ManyToManyField(
                blank=True,
                to='catalogue.NutzungsberechtigtOption',
                verbose_name='Nutzungsberechtigt',
            ),
        ),

        # 5. Copy data from old CharFields into new M2M fields
        migrations.RunPython(migrate_software_data, migrations.RunPython.noop),

        # 6. Drop the old CharField columns
        migrations.RemoveField('Software', 'nutzen_old'),
        migrations.RemoveField('Software', 'nutzungsberechtigt_old'),

        # 7. Rename M2M fields to their final names
        migrations.RenameField('Software', 'nutzen_new', 'nutzen'),
        migrations.RenameField('Software', 'nutzungsberechtigt_new', 'nutzungsberechtigt'),
    ]
