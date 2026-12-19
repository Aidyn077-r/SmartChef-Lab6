from django.db import migrations,models
class Migration(migrations.Migration):
    initial=True
    dependencies=[]
    operations=[migrations.CreateModel(name='Recipe',fields=[('id',models.BigAutoField(primary_key=True,serialize=False,auto_created=True,verbose_name='ID')),('ingredients',models.TextField()),('minutes',models.PositiveIntegerField(default=30)),('recipe',models.TextField()),('created_at',models.DateTimeField(auto_now_add=True))])]
