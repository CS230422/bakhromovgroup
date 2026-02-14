from django.db import models
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _


class BrandProject(models.Model):
    CATEGORY_WEBSITES = "web"
    CATEGORY_SMM = "smm"
    CATEGORY_ECOM = "ecom"
    CATEGORY_APPS = "apps"
    CATEGORY_BOTS = "bots"
    CATEGORY_ACCOUNTING = "acc"

    CATEGORY_CHOICES = [
        (CATEGORY_WEBSITES, _("Websites")),
        (CATEGORY_SMM, _("Social media")),
        (CATEGORY_ECOM, _("E-commerce")),
        (CATEGORY_APPS, _("Apps")),
        (CATEGORY_BOTS, _("Telegram bots")),
        (CATEGORY_ACCOUNTING, _("Accounting")),
    ]

    name = models.CharField(_("Name"), max_length=200)
    website_url = models.URLField(_("Link URL"))
    logo = models.ImageField(_("Logo"), upload_to="brand_logos/")
    category = models.CharField(
        _("Category"),
        max_length=10,
        choices=CATEGORY_CHOICES,
        default=CATEGORY_WEBSITES,
    )
    is_active = models.BooleanField(_("Is active"), default=True)
    order = models.PositiveIntegerField(_("Order"), default=0)

    class Meta:
        ordering = ["order", "name"]
        verbose_name = _("Brand project")
        verbose_name_plural = _("Brand projects")

    def __str__(self):
        return self.name


class CurrentProject(models.Model):
    title = models.CharField(_("Title"), max_length=180)
    status = models.CharField(_("Status"), max_length=60, default="In progress")
    summary = models.TextField(_("Summary"), blank=True)
    cover = models.ImageField(_("Cover"), upload_to="blog/projects/", blank=True, null=True)
    external_link = models.URLField(_("External link"), blank=True)
    is_active = models.BooleanField(_("Is active"), default=True)
    updated_at = models.DateTimeField(_("Updated at"), auto_now=True)

    class Meta:
        ordering = ["-updated_at"]
        verbose_name = _("Current project")
        verbose_name_plural = _("Current projects")

    def __str__(self):
        return self.title


class BlogPost(models.Model):
    TEAM_CHOICES = (
        ("development", _("Development")),
        ("smm", _("SMM")),
        ("accounting", _("Accounting")),
    )

    team = models.CharField(_("Team"), max_length=20, choices=TEAM_CHOICES)
    title = models.CharField(_("Title"), max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    excerpt = models.TextField(_("Excerpt"), blank=True)
    content = models.TextField(_("Content"), blank=True)

    cover = models.ImageField(_("Cover"), upload_to="blog/posts/", blank=True, null=True)
    video_url = models.URLField(_("Video URL"), blank=True)

    is_published = models.BooleanField(_("Is published"), default=True)
    created_at = models.DateTimeField(_("Created at"), auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = _("Blog post")
        verbose_name_plural = _("Blog posts")

    def __str__(self):
        return f"{self.get_team_display()} — {self.title}"

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title)[:200] or "post"
            candidate = base
            i = 1
            while BlogPost.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                i += 1
                candidate = f"{base}-{i}"
            self.slug = candidate
        super().save(*args, **kwargs)


class ContactMessage(models.Model):
    full_name = models.CharField(_("Full name"), max_length=120)
    email = models.EmailField(_("Email"))
    phone = models.CharField(_("Phone"), max_length=40, blank=True)
    subject = models.CharField(_("Subject"), max_length=160, blank=True)
    message = models.TextField(_("Message"))

    # simple anti-spam honeypot (hidden input)
    website = models.CharField(max_length=200, blank=True)

    created_at = models.DateTimeField(_("Created at"), auto_now_add=True)
    is_read = models.BooleanField(_("Is read"), default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = _("Contact message")
        verbose_name_plural = _("Contact messages")

    def __str__(self):
        return f"{self.full_name} — {self.email}"
