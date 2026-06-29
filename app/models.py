from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='profile_pics/')
    profession = models.CharField(max_length=200, help_text="Vergul bilan ajratib yozing. Masalan: Photographer, Developer")
    twitter = models.URLField(blank=True, null=True)
    facebook = models.URLField(blank=True, null=True)
    instagram = models.URLField(blank=True, null=True)
    linkedin = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name


class About(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    birthday = models.DateField()
    website = models.URLField()
    phone = models.CharField(max_length=20)
    city = models.CharField(max_length=100)
    age = models.IntegerField()
    degree = models.CharField(max_length=50)
    email = models.EmailField()
    freelance = models.CharField(max_length=50, default="Available")

    def __str__(self):
        return f"About {self.title}"


class ResumeExperience(models.Model):
    CATEGORY_CHOICES = (
        ('education', 'Education'),
        ('experience', 'Professional Experience'),
    )
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    title = models.CharField(max_length=200)
    years = models.CharField(max_length=50) 
    place = models.CharField(max_length=200) 
    description = models.TextField()

    def __str__(self):
        return f"{self.category.capitalize()} - {self.title}"


class PortfolioCategory(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class PortfolioItem(models.Model):
    category = models.ForeignKey(PortfolioCategory, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='portfolio/')
    project_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title

class Service(models.Model):
    icon_class = models.CharField(max_length=50, help_text="Masalan: bi bi-briefcase")
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name}"
