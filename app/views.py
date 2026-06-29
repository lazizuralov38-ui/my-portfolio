from django.shortcuts import render, redirect
from .models import Profile, About, ResumeExperience, PortfolioCategory, PortfolioItem, Service, ContactMessage

def index_view(request):

    profile = Profile.objects.first()
    about = About.objects.first()
    

    education = ResumeExperience.objects.filter(category='education')
    experience = ResumeExperience.objects.filter(category='experience')
    portfolio_categories = PortfolioCategory.objects.all()
    portfolio_items = PortfolioItem.objects.all()
    services = Service.objects.all()

    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        if name and email and message:
            ContactMessage.objects.create(
                name=name, email=email, subject=subject, message=message
            )
            return redirect('home') 

    context = {
        'profile': profile,
        'about': about,
        'education': education,
        'experience': experience,
        'portfolio_categories': portfolio_categories,
        'portfolio_items': portfolio_items,
        'services': services,
    }
    return render(request, 'index.html', context)
    