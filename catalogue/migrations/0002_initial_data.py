from django.db import migrations


def add_lorem_ipsum(apps, schema_editor):
    Software = apps.get_model('catalogue', 'Software')
    Software.objects.create(
        name='Lorem Ipsum Office Suite',
        hersteller='Musterhersteller GmbH',
        beschreibung=(
            'Lorem ipsum dolor sit amet, consectetur adipiscing elit. '
            'Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. '
            'Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris '
            'nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in '
            'reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur.'
        ),
        nutzen='lehre',
        nutzungsberechtigt='alle',
        link='https://example.com',
        support='support@example.com',
    )


class Migration(migrations.Migration):

    dependencies = [
        ('catalogue', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(add_lorem_ipsum, migrations.RunPython.noop),
    ]
