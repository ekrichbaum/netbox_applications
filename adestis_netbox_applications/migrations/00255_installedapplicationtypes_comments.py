from django.db import migrations, models


def add_comments_if_missing(apps, schema_editor):
    model = apps.get_model('adestis_netbox_applications', 'InstalledApplicationTypes')
    with schema_editor.connection.cursor() as cursor:
        columns = schema_editor.connection.introspection.get_table_description(
            cursor, model._meta.db_table
        )
    if 'comments' not in {column.name for column in columns}:
        field = models.TextField(blank=True)
        field.set_attributes_from_name('comments')
        schema_editor.add_field(model, field)


class Migration(migrations.Migration):

    dependencies = [
        ('adestis_netbox_applications', '0024_softwareversion_remove_permission'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[migrations.RunPython(add_comments_if_missing)],
            state_operations=[
                migrations.AddField(
                    model_name='installedapplicationtypes',
                    name='comments',
                    field=models.TextField(blank=True),
                ),
            ],
        ),
    ]
