from django.db import models

class Brand(models.Model):

    name = models.CharField(max_length=50)
    logo = models.ImageField("images/", null=True , blank=True)

    def __str__(self):
        return self.name    

class Cars(models.Model):

    name = models.CharField(max_length=50)
    year = models.IntegerField(default=0)
    mileage = models.IntegerField(default=0)
    color = models.CharField(null=True , blank=True)
    brand = models.ForeignKey(Brand , on_delete=models.CASCADE)
    images = models.ImageField("images/" , null=True , blank=True)  

    def __str__(self):
        return self.name