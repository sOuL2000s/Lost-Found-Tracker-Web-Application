# items/models.py

from django.db import models
from django.contrib.auth.models import User # For linking items to users later (optional for now)
# from django.contrib.gis.db import models as gis_models # Uncomment if you plan to use PostGIS

class LostFoundItem(models.Model):
    ITEM_CATEGORIES = [
        ('wallet', 'Wallet'),
        ('keys', 'Keys'),
        ('pet', 'Pet'),
        ('document', 'Document (ID, Passport, etc.)'),
        ('electronics', 'Electronics (Phone, Laptop, etc.)'),
        ('jewelry', 'Jewelry'),
        ('apparel', 'Apparel (Clothing, Bag)'),
        ('bag', 'Bag'),
        ('other', 'Other'),
    ]

    ITEM_STATUS = [
        ('lost', 'Lost'),
        ('found', 'Found'),
    ]

    # Basic item information
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=ITEM_CATEGORIES, default='other')
    item_type = models.CharField(max_length=10, choices=ITEM_STATUS) # Is it 'lost' or 'found'?

    # Location and date
    location_description = models.CharField(max_length=255, help_text="e.g., 'Near Central Park fountain', 'Bus stop on Main St.'")
    # lat_lon = gis_models.PointField(null=True, blank=True) # For geographic coordinates
    date_lost_found = models.DateField()
    timestamp = models.DateTimeField(auto_now_add=True) # When the post was created

    # Contact & Images
    contact_email = models.EmailField() # This will be auto-filled for logged-in users
    contact_phone = models.CharField(max_length=20, blank=True, null=True, help_text="Optional: Your phone number.")
    # Add a more descriptive contact field (e.g., "John Doe (john@example.com)")
    contact_description = models.CharField(max_length=255, blank=True, help_text="Who to contact (auto-filled if logged in)")

    image = models.ImageField(upload_to='item_images/', blank=True, null=True) # Requires Pillow

    # Status of the post itself
    is_resolved = models.BooleanField(default=False)
    
    # Link to a user if authenticated (OPTIONAL - you could rely on email for now)
    poster = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.get_item_type_display()}: {self.title} in {self.location_description}"

    class Meta:
        ordering = ['-timestamp'] # Order items by newest first
        verbose_name = "Lost or Found Item"
        verbose_name_plural = "Lost or Found Items"