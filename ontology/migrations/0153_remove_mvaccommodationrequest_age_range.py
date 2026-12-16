from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("ontology", "0152_remove_mvgroup_age_range"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            # columns stay for now: the egress merge and silver transforms
            # still write them, and dropping them is a separate coordinated release
            database_operations=[],
            state_operations=[
                migrations.RemoveField(
                    model_name="mvaccommodationrequest",
                    name="max_age",
                ),
                migrations.RemoveField(
                    model_name="mvaccommodationrequest",
                    name="min_age",
                ),
            ],
        ),
    ]
