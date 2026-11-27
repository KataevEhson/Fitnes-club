from django.contrib import admin
from .models import *

admin.site.register(Category)
admin.site.register(Training)
admin.site.register(ConfirmEmail, list_select_related=('user',))
admin.site.register(User)
