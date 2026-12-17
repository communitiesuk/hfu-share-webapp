from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("ontology", "0150_remove_mvvolunteer_age"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            # column stays for now: the egress merge and silver transforms
            # still write it, and dropping it is a separate coordinated release
            database_operations=[],
            state_operations=[
                migrations.RemoveField(
                    model_name="mvperson",
                    name="age",
                ),
            ],
        ),
    ]
