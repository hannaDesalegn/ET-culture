from django.db import migrations


def rename(apps, schema_editor):
    Contest = apps.get_model("exhibit", "Contest")
    Contest.objects.filter(title="Best outfit").update(
        title="Best Cultural Outfit",
        intro="Celebrating the attendee whose outfit best honours an Ethiopian culture. Tap the heart on your favourite.",
    )


class Migration(migrations.Migration):
    dependencies = [("exhibit", "0008_award_wording")]
    operations = [migrations.RunPython(rename, migrations.RunPython.noop)]
