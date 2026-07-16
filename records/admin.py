from django.contrib import admin
from .models import Organization, UserProfile, Animal, AnimalAssets

# Register your models here.
admin.site.register(Organization)
admin.site.register(UserProfile)
admin.site.register(Animal)
admin.site.register(AnimalAssets)