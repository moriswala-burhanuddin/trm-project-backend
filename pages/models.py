from django.db import models

class HomePage(models.Model):
    """Singleton model to manage Home Page content"""
    hero_title = models.CharField(max_length=200, default="Welcome to TMR")
    
    # Hero Images (Up to 5 as requested)
    hero_image_1 = models.ImageField(upload_to='home/hero/', blank=True)
    hero_image_2 = models.ImageField(upload_to='home/hero/', blank=True)
    hero_image_3 = models.ImageField(upload_to='home/hero/', blank=True)
    hero_image_4 = models.ImageField(upload_to='home/hero/', blank=True)
    hero_image_5 = models.ImageField(upload_to='home/hero/', blank=True)

    # Social Links
    facebook_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    tiktok_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    
    class Meta:
        verbose_name = "Home Page Configuration"
        verbose_name_plural = "Home Page Configuration"

    def __str__(self):
        return "Home Page Settings"

    def save(self, *args, **kwargs):
        # Ensure only one instance exists
        if not self.pk and HomePage.objects.exists():
            return
        super(HomePage, self).save(*args, **kwargs)

class AboutPage(models.Model):
    """Singleton model for About Us content"""
    title = models.CharField(max_length=200, default="About Us")
    mission = models.TextField(blank=True)
    vision = models.TextField(blank=True)
    content = models.TextField(help_text="Main About Us text")
    image = models.ImageField(upload_to='pages/about/', blank=True)

    # SEO
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField(blank=True)

    class Meta:
        verbose_name = "About Page Configuration"
        verbose_name_plural = "About Page Configuration"

    def __str__(self):
        return "About Page Settings"
    
    def save(self, *args, **kwargs):
        if not self.pk and AboutPage.objects.exists():
            return
        super(AboutPage, self).save(*args, **kwargs)
