from django.contrib import admin
from .models import Profile, About, ResumeExperience, PortfolioCategory, PortfolioItem, Service, ContactMessage

admin.site.register(Profile)
admin.site.register(About)
admin.site.register(ResumeExperience)
admin.site.register(PortfolioCategory)
admin.site.register(PortfolioItem)
admin.site.register(Service)
admin.site.register(ContactMessage)