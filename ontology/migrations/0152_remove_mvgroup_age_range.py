from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("ontology", "0151_remove_mvperson_age"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            # columns stay for now: the egress merge and silver transforms
            # still write them, and dropping them is a separate coordinated release
            database_operations=[],
            state_operations=[
                migrations.RemoveField(
                    model_name="mvgroup",
                    name="max_age",
                ),
                migrations.RemoveField(
                    model_name="mvgroup",
                    name="min_age",
                ),
            ],
        ),
    ]
