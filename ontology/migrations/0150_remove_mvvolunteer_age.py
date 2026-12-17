from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("ontology", "0149_alter_mvinteraction_interaction_contact"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            # column stays for now: the egress merge and silver transforms
            # still write it, and dropping it is a separate coordinated release
            database_operations=[],
            state_operations=[
                migrations.RemoveField(
                    model_name="mvvolunteer",
                    name="age",
                ),
            ],
        ),
    ]
