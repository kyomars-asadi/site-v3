from django.db import models

# Create your models here.

# //////////اسلایدر صفحه اصلی /////////////////

class slider (models.Model):
    img = models.ImageField(upload_to="slider/")
    title=models.CharField(max_length=50)
    text=models.CharField(max_length=50)

    def __str__(self):
        return self.title
    

# ////////// محصولات /////////////////

class Product (models.Model):
    CATEGORY_CHOICES = (
        ("kafshor", "کفشور"),
        ("chasb", "چسب کاشی"),
        ("steel", "مقاطع استیل"),
    )
    img = models.ImageField(upload_to="Product/")
    title=models.CharField(max_length=50)
    price=models.IntegerField()
    category=models.CharField(max_length=20,choices=CATEGORY_CHOICES)

    def __str__(self):
        return self.title
    
# //////////قسمت درباره ما در صفحه اصلی /////////////////
   
class indexAbout (models.Model):
    img_right = models.ImageField(upload_to="slider/")
    img_left = models.ImageField(upload_to="slider/")
    title=models.CharField(max_length=50)
    text=models.CharField(max_length=500)

    def __str__(self):
        return self.title 
    

# //////////تماس با ما /////////////////

class ContactMessage(models.Model):
    name = models.CharField(max_length=100, verbose_name="اسم")
    email = models.EmailField(verbose_name="ایمیل")
    message = models.TextField(verbose_name="پیام")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ارسال")

    def __str__(self):
        return self.name
    

# //////////درباره ما /////////////////

class TeamMember(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام")
    role = models.CharField(max_length=100, verbose_name="سمت")
    image = models.ImageField(upload_to='team/', verbose_name="تصویر")

    def __str__(self):
        return self.name


class AboutContent(models.Model):
    hero_title = models.CharField(max_length=200, verbose_name="عنوان هرو")
    hero_subtitle = models.TextField(verbose_name="متن هرو")
    hero_image = models.ImageField(upload_to='about/', verbose_name="تصویر هرو")

    mission_title = models.CharField(max_length=200, verbose_name="عنوان ماموریت")
    mission_text = models.TextField(verbose_name="متن ماموریت")
    mission_image = models.ImageField(upload_to='about/', verbose_name="تصویر ماموریت")



    def __str__(self):
        return "محتوای صفحه درباره ما"

    
    # //////////******/////////////////