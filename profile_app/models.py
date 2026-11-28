from django.db import models


class Profile(models.Model):
    full_name = models.CharField(max_length=100, default="Alex Morgan")
    username = models.CharField(max_length=50, default="alexmorgan")
    bio = models.CharField(
        max_length=160,
        default="Photographer · Traveler · Coffee lover",
    )
    location = models.CharField(max_length=100, default="San Francisco, California")
    profile_picture = models.ImageField(
        upload_to="profile_pictures/",
        blank=True,
        null=True,
    )
    cover_photo = models.ImageField(
        upload_to="cover_photos/",
        blank=True,
        null=True,
    )

    def __str__(self):
        return self.full_name


class Post(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="posts")
    content = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.content[:50]


class Product(models.Model):
    CATEGORY_CHOICES = [
        ("Electronics", "Electronics"),
        ("Clothing", "Clothing"),
        ("Home", "Home"),
        ("Sports", "Sports"),
        ("Books", "Books"),
        ("Beauty", "Beauty"),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES)
    stock = models.PositiveIntegerField(default=0)
    image_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.name
