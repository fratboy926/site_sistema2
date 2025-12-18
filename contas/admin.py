#from django.contrib import admin
#from .models import Conta
#from .models import MyUser
#from django.contrib import admin
#from .models import MyUser

#from django.contrib import admin
#from .models import MyUser
from django.contrib import admin
from .models import MyUser

@admin.register(MyUser)
class MyUserAdmin(admin.ModelAdmin):
    list_display = ('email', 'first_name', 'last_name', 'is_staff')









#@admin.register(Conta)
#class ContaAdmin(admin.ModelAdmin):
    #list_display = ('id', 'nome', 'saldo', 'criado_em')
    #search_fields = ('nome',)


#admin.site.register(Conta)


#@admin.register(MyUser)
#class MyUserAdmin(admin.ModelAdmin):
    #list_display = ('id', 'email','first_name','last_name' 'is_active', 'is_staff')
    #list_display = ('email', 'is_staff', 'is_active', 'is_superuser')


#@admin.register(MyUser)
#class MyUserAdmin(admin.ModelAdmin):
    #list_display = ('email', 'first_name', 'last_name', 'is_staff')
    #search_fields = ('email',)
    # 
#@admin.register(MyUser)
#class MyUserAdmin(admin.ModelAdmin):
    #list_display = ('email', 'first_name', 'last_name', 'is_staff')
 


   # first_name_fields = ('first_name',)
   # last_name_fields = ('last_name',)
   # Required_fields = ('first_name','last_name')

   # obejcts = MyUser.objects

   # def __str__(self):
        #return self.email
    
   # def get_full_name(self):
       # return f"{self.first_name} {self.last_name}"

   # first_name = models.CharField(max_length=150, blank=True)
   # last_name = models.CharField(max_length=150, blank=True)

   # is_active = models.BooleanField(default=True)
   # is_staff = models.BooleanField(default=False)

   # objects = MyUserManager()   
    




# Register your models here.
