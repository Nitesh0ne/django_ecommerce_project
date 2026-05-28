from django.db.models.signals import post_save
from django.dispatch import reciver
from django.conf import settings
from myapp.models import Profile,Vendor


@reciver(post_save, sender=settings.AUTH_USER_MODEL)
def create_profile(sender, instance, created, **kwargs):
    if created: 
        Profile.objects.create(user=instance)
        if instance.is_vendor:
            Vendor.objects.create(user=instance)




@reciver(post_save, sender=settings.AUTH_USER_MODEL)
def save_profile(sender, instance, **kwargs):
    if hasattr(instance,'profile')
         instance.profile.save()




