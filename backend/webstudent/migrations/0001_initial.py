from django.db import migrations, models
import django.db.models.deletion
import django.db.models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='Semester',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('student_id', models.CharField(db_index=True, max_length=64)),
                ('student_name', models.CharField(db_index=True, max_length=128)),
                ('subject', models.CharField(db_index=True, max_length=64)),
                ('score', models.IntegerField()),
                ('max_score', models.IntegerField()),
                ('exam_date', models.DateField()),
            ],
        ),
        migrations.AddConstraint(
            model_name='semester',
            constraint=models.CheckConstraint(check=models.Q(('score__gte', 0), ('score__lte', django.db.models.F('max_score'))), name='score_bounds'),
        ),
    ]
