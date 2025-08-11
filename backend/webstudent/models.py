from django.db import models

class Semester(models.Model):
    student_id = models.CharField(max_length=64, db_index=True)
    student_name = models.CharField(max_length=128, db_index=True)
    subject = models.CharField(max_length=64, db_index=True)
    score = models.IntegerField()
    max_score = models.IntegerField()
    exam_date = models.DateField()

    class Meta:
        constraints = [
            models.CheckConstraint(
                check=models.Q(score__gte=0) & models.Q(score__lte=models.F("max_score")),
                name="score_bounds",
            )
        ]

    def __str__(self):
        return f"{self.student_name} - {self.subject} ({self.score}/{self.max_score})"
