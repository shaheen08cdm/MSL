from django.db import models

class Team(models.Model):
    name = models.CharField(max_length=100)
    budget = models.IntegerField(default=20000)
    spent = models.IntegerField(default=0)

    def remaining_budget(self):
        return self.budget - self.spent

    def __str__(self):
        return self.name