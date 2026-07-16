import uuid
from django.db import models
from django.contrib.auth.models import User

# ORGANIZATION MODEL
class Organization(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    slug = models.SlugField(max_length=100, unique=True, help_text="Used in URLs (e.g., 'happy-tails-rescue')")
    name = models.CharField(max_length=255)
    logo_url = models.URLField(max_length=500, blank=True, null=True)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

    # Address details
    address_street = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=20)

    # About
    operating_hours = models.TextField(blank=True, null=True)
    mission_statement = models.TextField(blank=True, null=True)
    adoption_policy = models.TextField(blank=True, null=True)
    facebook_url = models.CharField(max_length=500, blank=True, null=True)
    instagram_url = models.CharField(max_length=500, blank=True, null=True)
    twitter_url = models.CharField(max_length=500, blank=True, null=True)
    tiktok_url = models.CharField(max_length=500, blank=True, null=True)
    youtube_url = models.CharField(max_length=500, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True, help_text="Designates if this organization is active on the platform")
    tax_id = models.CharField(max_length=50, blank=True, null=True, verbose_name="EIN / Tax ID")

    def __str__(self):
        return self.name
    
# USER PROFILE MODEL (The Security Bridge)
class UserProfile(models.Model):
    # Links a standard Django User to an Organization
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="users")

    def __str__(self):
        return f"{self.user.username} ({self.organization.name})"
    
# ANIMAL MODEL
class Animal(models.Model):
    STATUS_CHOICES = [
        ('AVAILABLE', 'Available for Adoption/Foster'),
        ('PENDING', 'Adoption Pending'),
        ('ADOPTED', 'Adopted'),
        ('FOSTER', 'In Foster Care'),
        ('MEDICAL', 'Medical Hold'),
    ]

    SIZE_CHOICES = [
        ('SMALL', 'Small'),
        ('MEDIUM', 'Medium'),
        ('LARGE', 'Large'),
        ('XLARGE', 'Extra Large'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="animals")

    name = models.CharField(max_length=100)
    species = models.CharField(max_length=100, help_text="e.g., Dog, Cat, Rabbit")
    breed_primary = models.CharField(max_length=150)
    breed_secondary = models.CharField(max_length=150, blank=True, null=True)
    sex = models.CharField(max_length=50, choices=[('MALE', 'Male'), ('FEMALE', 'Female')])
    altered = models.BooleanField(default=False, verbose_name="Spayed/Neutered")
    microchip_number = models.CharField(max_length=100, blank=True, null=True)

    date_of_birth = models.DateField(blank=True, null=True)
    age_years = models.PositiveIntegerField(blank=True, null=True)
    age_months = models.PositiveIntegerField(blank=True, null=True)
    size = models.CharField(max_length=20, choices=SIZE_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="AVAILABLE")

    description = models.TextField(blank=True, null=True)
    temperament = models.TextField(blank=True, null=True)
    behavioral_notes = models.TextField(blank=True, null=True)
    good_with_dogs = models.BooleanField(null=True, blank=True)
    good_with_cats = models.BooleanField(null=True, blank=True)
    good_with_kids = models.BooleanField(null=True, blank=True)
    medical_records_url = models.URLField(max_length=500, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    adopted_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.species}) - {self.organization.name}"
    
# ANIMAL ASSETS
class AnimalAssets(models.Model):
    ASSET_TYPE_CHOICES = [
        ('PHOTO', 'Photo'),
        ('VIDEO', 'Video'),
        ('DOCUMENT', 'Document / Medical Record'),
    ]

    class Meta:
        verbose_name = "Animal Asset"
        verbose_name_plural = "Animal assets"
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE, related_name="assets")

    file_url = models.URLField(max_length=500, help_text="Direct link to the file in Cloud Storage")
    asset_type = models.CharField(max_length=20, choices=ASSET_TYPE_CHOICES, default='PHOTO')
    title = models.CharField(max_length=150, blank=True, null=True, help_text="Optional Title (e.g., 'Rabies Certificate', 'Playtime Video')")

    is_primary = models.BooleanField(default=False, help_text="For PHOTO assets | Sets this photo as the main avatar")

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_asset_type_display()} - {self.title or 'Untitled'} for {self.animal.name}"