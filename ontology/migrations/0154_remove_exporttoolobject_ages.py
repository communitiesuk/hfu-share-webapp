from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("ontology", "0153_remove_mvaccommodationrequest_age_range"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            # columns stay for now: the egress merge and silver transforms
            # still write them, and dropping them is a separate coordinated release
            database_operations=[],
            state_operations=[
                migrations.RemoveField(
                    model_name="exporttoolobject",
                    name="person_age",
                ),
                migrations.RemoveField(
                    model_name="exporttoolobject",
                    name="sponsor_age",
                ),
            ],
        ),
    ]
