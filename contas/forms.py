"""from django import forms
from .models import MyUser

from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError  
from contas.models import MyUser


from django.contrib.auth import get_user_model  






User = get_user_model()

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('email',)"""


"""User = get_user_model()

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('email', 'password1', 'password2')       


class UserRegisterForm(forms.ModelForm):
    password1 = forms.CharField(
        label="Senha",
        widget=forms.PasswordInput
    )
    password2 = forms.CharField(
        label="Confirmar senha",
        widget=forms.PasswordInput
    )"""

     #class Meta:
     #   model = MyUser
      #  fields = ["email"]

   # def clean(self):
    #    cleaned_data = super().clean()
     #   p1 = cleaned_data.get("password1")
      #  p2 = cleaned_data.get("password2")

       # if p1 and p2 and p1 != p2:
           # raise forms.ValidationError("As senhas não coincidem")

        #return cleaned_data

   # def save(self, commit=True):
       # user = super().save(commit=False)
        #user.set_password(self.cleaned_data["password1"])
       # user.is_active = True
       # if commit:
        #    user.save()
        #return user
    


"""class CustomUserCreationForm(UserCreationForm):
    password1 = forms.CharField(label="Senha", widget=forms.PasswordInput) 
    password2 = forms.CharField(label="Confirmar Senha", widget=forms.PasswordInput)

    class Meta:
        model = MyUser
        fields = ('email', 'first_name', 'last_name', 'password1', 'password2')
        labels = {
            'email': 'Email', 
            'first_name': 'Nome', 
            'last_name': 'Sobrenome', 
            'is_active': 'Usúario Ativo?'
        }
#User = get_user_model()"""

#class CustomUserCreationForm(UserCreationForm):
   # class Meta:
   #     model = User
    #    fields = ('email', 'password1', 'password2')

       # def __init__(self, *args, **kwargs):
          #  super(CustomUserCreationForm, self).__init__(*args, **kwargs)
           # for field_name, field in self.fields.items():
            #    if field.widget.__class__ in [forms.CheckboxInput, forms.RadioSelect]:
            #       field.widget.attrs['class'] = 'form-check-input'
           # else:
              #     field.widget.attrs['class'] = 'form-control' 



     #def save(self, commit=True):
      #      user = super().save(commit=False)
       #     user.set_password(self.cleaned_data["password1"])
        #    user.is_active = True
         #   if commit:
          #       user.save()
           # return user


    #def clean_password2(self):
        # Check that the two password entries match
     #       password1 = self.cleaned_data.get("password1")
      #      password2 = self.cleaned_data.get("password2")
       #     if password1 and password2 and password1 != password2:
        #       raise ValidationError("Senha não estão iguais!")
         #   return password2
     
"""from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError


User = get_user_model()

class CustomUserCreationForm(UserCreationForm):
     class Meta:
        model = MyUser
        fields = ("username", "email")

        from django import forms

class LoginForm(forms.Form):
    email = forms.EmailField(label="Email")
    password = forms.CharField(
        widget=forms.PasswordInput,
        label="Senha"
    )
    def __init__(self, *args, **kwargs):
        super(LoginForm, self).__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if field.widget.__class__ in [forms.CheckboxInput, forms.RadioSelect]:
                field.widget.attrs['class'] = 'form-check-input'
            else:
                field.widget.attrs['class'] = 'form-control'

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError

User = get_user_model()

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "email")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_active = True
        if commit:
            user.save()
        return user
    


class LoginForm(forms.Form):
    username = forms.CharField(label="Usuário")
    password = forms.CharField(
        widget=forms.PasswordInput,
        label="Senha"
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control


from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError

User = get_user_model()

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "email")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_active = True
        if commit:
            user.save()
        return user
    

class LoginForm(forms.Form):
    username = forms.CharField(label="Usuário")
    password = forms.CharField(
        widget=forms.PasswordInput,
        label="Senha"
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"""


from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError

User = get_user_model()


class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "email")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_active = True
        if commit:
            user.save()
        return user
    

class LoginForm(forms.Form):
    username = forms.CharField(label="Usuário")
    password = forms.CharField(
        widget=forms.PasswordInput,
        label="Senha"
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"


class UserRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "email")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_active = True
        if commit:
            user.save()
        return user
