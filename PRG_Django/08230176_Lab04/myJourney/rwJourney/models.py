from django.db import models

# Model for Learning Journey
class LearningJourney(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    def str(self):
        return self.title

# Model for About Me
class AboutMe(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    location = models.CharField(max_length=100)
    hobbies = models.TextField()

    def str(self):
        return self.name