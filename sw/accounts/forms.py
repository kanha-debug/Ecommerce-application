from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import User, Address

W = {'class': 'form-input'}

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput({**W,'placeholder':'Password'}))
    password2 = forms.CharField(widget=forms.PasswordInput({**W,'placeholder':'Confirm Password'}),label='Confirm')
    class Meta:
        model = User
        fields = ('first_name','last_name','email','phone')
        widgets = {
            'first_name': forms.TextInput({**W,'placeholder':'First Name'}),
            'last_name': forms.TextInput({**W,'placeholder':'Last Name'}),
            'email': forms.EmailInput({**W,'placeholder':'Email'}),
            'phone': forms.TextInput({**W,'placeholder':'Phone (optional)'}),
        }
    def clean(self):
        cd = super().clean()
        if cd.get('password') != cd.get('password2'):
            raise forms.ValidationError('Passwords do not match.')
        return cd
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit: user.save()
        return user

class LoginForm(AuthenticationForm):
    username = forms.EmailField(widget=forms.EmailInput({**W,'placeholder':'Email','autofocus':True}))
    password = forms.CharField(widget=forms.PasswordInput({**W,'placeholder':'Password'}))

class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name','last_name','phone')
        widgets = {f: forms.TextInput(W) for f in ('first_name','last_name','phone')}

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ('full_name','street','street2','city','state','zip_code','country','is_default')
        widgets = {f: forms.TextInput(W) for f in ('full_name','street','street2','city','state','zip_code','country')}
    def __init__(self,*a,**k):
        super().__init__(*a,**k)
        self.fields['street2'].required = False
        self.fields['is_default'].widget = forms.CheckboxInput()
