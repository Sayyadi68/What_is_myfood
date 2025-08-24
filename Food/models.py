from django.db import models


class Food(models.Model):
    name = models.TextField(blank= True , null=True)
    stuffs = models.TextField(blank= True , null=True)
    how_to_cock = models.TextField(blank= True , null=True)
    manytomany_stuff = models.ManyToManyField('FoodStuff')
    
    def __str__(self):
        return f"{self.name}"

class FoodStuffGrop(models.Model):
    name = models.TextField()
    
    
    def __str__(self):
        return f"{self.name}"

class FoodStuff(models.Model):
    name = models.TextField()
    category = models.ForeignKey( FoodStuffGrop , on_delete=models.CASCADE )
    
    
    def __str__(self):
        return f"{self.name}"
    
    