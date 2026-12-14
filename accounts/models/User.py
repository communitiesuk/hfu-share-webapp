import logging

from auditlog.signals import post_log
from django.contrib.auth.models import AbstractUser, UserManager
from django.db import models
from django.db.models import Case, Q, Value, When
from django.db.models.functions import Concat
from django.dispatch import receiver
from django.utils.translation import gettext_lazy as _

from accounts.enums import GroupType
from accounts.utils import normalize_group_input
from case_management import settings
from case_management.settings import ADMIN_USER_CREATED_EMAIL_TEMPLATE
from webapp.notify import send_email

logger = logging.getLogger(__name__)


class UserQuerySet(models.QuerySet):
    def with_full_name(self):
        missing_first_name = Q(first_name__isnull=True) | Q(first_name__exact="")
        missing_last_name = Q(last_name__isnull=True) | Q(last_name__exact="")

        return self.annotate(
            full_name_or_email=Case(
                When(
                    missing_first_name | missing_last_name,
                    then="email",
                ),
                default=Concat("first_name", Value(" "), "last_name"),
                output_field=models.TextField(),
            )
        )


class CustomUserManager(UserManager):
    use_in_migrations = False

    def get_queryset(self):
        return UserQuerySet(self.model, using=self._db).with_full_name()


class User(AbstractUser):
    objects = CustomUserManager()

    USERNAME_FIELD = "email"
    email = models.EmailField(_("email address"), unique=True)
    REQUIRED_FIELDS = ["username"]  # Only used for superuser creation from the console
    entra_oid = models.UUIDField(null=True)
    entra_tid = models.UUIDField(null=True)
    first_name = models.CharField(
        _("first name"), max_length=150, blank=True, null=True
    )
    last_name = models.CharField(_("last name"), max_length=150, blank=True, null=True)

    def is_dev(self):
        return self.groups.filter(groupinfo__group_type=GroupType.DEV).exists()

    def is_la(self):
        return GroupType.LOCAL_AUTHORITY in self.get_group_types()

    def is_home_office(self):
        return self.groups.filter(groupinfo__group_type=GroupType.HOME_OFFICE).exists()

    def is_support(self):
        return self.groups.filter(
            groupinfo__group_type=GroupType.SERVICE_SUPPORT
        ).exists()

    def is_mhclg(self):
        return self.groups.filter(groupinfo__group_type=GroupType.MHCLG).exists()

    def is_da(self):
        return self.groups.filter(
            groupinfo__group_type=GroupType.DEVOLVED_ADMINISTRATION
        ).exists()

    def get_group_types(self) -> set[str]:
        group_types = set(self.groups.values_list("groupinfo__group_type", flat=True))
        if GroupType.LOCAL_AUTHORITY_BROWSER_TEST in group_types:
            group_types.add(GroupType.LOCAL_AUTHORITY)
        return group_types

    @normalize_group_input
    def is_in_group_types(self, group_types) -> bool:
        return bool(self.get_group_types() & set(group_types))

    def get_initials(self) -> str:
        initials = ""

        if self.first_name:
            initials += self.first_name[0]

        if self.last_name:
            initials += self.last_name[0]

        return initials.upper()

    def get_pii_safe_record_name(self) -> str:
        return self.get_initials() or self.email[:3]

    class Meta:
        constraints = [
            models.UniqueConstraint(name="entra_id", fields=["entra_oid", "entra_tid"])
        ]


def get_superuser_emails_excluding_new_user(username: str) -> list[str]:
    if settings.DEBUG:
        # Avoid raising the error when developing locally
        return []
    superusers = User.objects.filter(is_superuser=True).exclude(username=username)
    if superusers.count() == 0:
        # Throw an error if the new user has removed all the other superusers
        # to ensure we are still alerted if there's no-one to email
        raise Exception(
            "No existing superuser accounts found when "
            "alerting on new staff/superuser permissions. "
            "Please investigate immediately."
        )

    return [su.email for su in superusers]


@receiver(post_log, sender=User)
def check_for_staff_permissions_change(sender, **kwargs):
    """
    Notify HfU admins if an audit log is created following
    granting a user admin permissions
    """
    instance = kwargs.pop("instance", None)
    changes = kwargs.pop("changes", None)
    if not (instance or changes):
        return

    # check if there is a permissions change
    changes_to_alert_on = [
        ("None", "True"),
        ("False", "True"),
    ]
    changed_to_staff = changes.get("is_staff") in changes_to_alert_on
    changed_to_superuser = changes.get("is_superuser") in changes_to_alert_on

    if changed_to_staff or changed_to_superuser:
        logger.info("User has been made an admin: %s", instance.username)

        superuser_emails = get_superuser_emails_excluding_new_user(instance.username)
        for email in superuser_emails:
            send_email(
                email,
                ADMIN_USER_CREATED_EMAIL_TEMPLATE,
                {"username": instance.username},
            )
            logger.info("Email has been sent to existing superusers for review.")
