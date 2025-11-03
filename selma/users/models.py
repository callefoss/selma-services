from django.contrib.auth.models import AbstractUser
from django.db.models import CharField, EmailField, BooleanField
from django.db import models
from django.urls import reverse
from django.utils.translation import gettext_lazy as _

from selma.users.managers import UserManager


class User(AbstractUser):
    """
    Default custom user model for Copy From.
    If adding fields that need to be filled at user signup,
    check forms.SignupForm and forms.SocialSignupForms accordingly.
    """

    # First and last name do not cover name patterns around the globe
    name = CharField(_("Name of User"), blank=True, max_length=255)
    first_name = None  # type: ignore
    last_name = None  # type: ignore
    email = EmailField(_("email address"), unique=True)
    username = None  # type: ignore
    entrepreneur = BooleanField(_("Is entrepreneur"), default=False)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = UserManager()

    def get_absolute_url(self) -> str:
        """Get URL for user's detail view.

        Returns:
            str: URL for user detail.

        """
        return reverse("users:detail", kwargs={"pk": self.id})


class UserDetails(models.Model):

    """
    Model storing additional details about the booking user
    """

    user = models.OneToOneField('users.User', on_delete=models.CASCADE)

    first_name = CharField(max_length=30)
    last_name = CharField(max_length=40)
    address = CharField(max_length=40)
    floor = CharField(max_length=10, null=True, blank=True)
    code = CharField(max_length=10, null=True, blank=True)
    city = CharField(max_length=40)
    zip = CharField(max_length=40)
    email = EmailField(_("email address"), unique=True)
