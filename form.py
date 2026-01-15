from django import forms
from .models import Auth_user

class user_registrationform(forms.ModelForm):
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Confirm password', widget=forms.PasswordInput)

    class Meta:
        model = Auth_user
        fields = ('username', 'email', 'password1', 'password2')

    def clean_password2(self):
            password1 = self.cleaned_data.get('password1')
            password2 = self.cleaned_data.get('password2')
            if password1 and password2 and password1 != password2:
                raise forms.ValidationError('Passwords Does not match')
            return password2

    def save(self, commit=True):
            # Manually create user - NO super().save()
            user = Auth_user.objects.create_user(
                username=self.cleaned_data['username'],
                email=self.cleaned_data['email'],
                password=self.cleaned_data['password1']  # Hashes automatically
            )
            return user


        

class Login_form(forms.Form):
    username = forms.CharField(label='Username')
    password = forms.CharField(label='Password', widget=forms.PasswordInput)
        