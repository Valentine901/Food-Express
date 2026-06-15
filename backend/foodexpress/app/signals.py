from django.db.models.signals import post_save
from django.contrib.auth import get_user_model 
from .models import Profile  
from django.dispatch import receiver

# to use my own model instead of the django default model.
User = get_user_model()

@receiver(post_save, sender=User)
# create_profile is the func that run when sender triggers an action(user created).
def create_user_profile(sender, instance, created, **kwargs):
    if created: 
        Profile.objects.create(
            user=instance
        )
# user is the sender that triggers the action after created.


# or use this method 
# def run_task(sender, instance, created, **kwargs):
#     if created: 
#         Profile.objects.create(
#             user = instance
#         )

# post_save.connect(run_task, sender=User)

# this action is triggered when a user is updated so it can get updated too.
@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    if hasattr(instance,  "profile"):
        instance.profile.save()