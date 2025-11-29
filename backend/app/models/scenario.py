from django.db import models
from django.core.validators import MinValueValidator


class ScenarioConfig(models.Model):
    name = models.CharField(max_length=32, unique=True)
    stress_weekend_reduction = models.FloatField(
        default=0.15, validators=[MinValueValidator(0.0)]
    )
    stress_overtime_increase = models.FloatField(default=0.05)
    stress_error_increase = models.FloatField(default=0.02)
    done_tasks_per_meeting = models.IntegerField(default=50)
    train_skill_increase_rate = models.FloatField(default=0.1)
    cost_member_team_event = models.FloatField(default=500.0)
    randomness = models.TextField(default="full")  # 'full', 'semi', 'none'
