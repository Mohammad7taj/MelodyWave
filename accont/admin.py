from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from accont.models import CustomUser

class CustomUserAdmin(UserAdmin):

    fieldsets = UserAdmin.fieldsets + (
        ('اطلاعات اضافی', {
            'fields': ('phon_number', 'address', 'bio', 'birthdate', 'profil_pic'),
        }),
    )
    

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('اطلاعات اضافی', {
            'fields': ('phon_number', 'address', 'bio', 'birthdate', 'profil_pic'),
        }),
    )
    

    list_display = ['username', 'is_staff', 'is_superuser']


admin.site.register(CustomUser, CustomUserAdmin)