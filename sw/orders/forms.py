from django import forms
from .models import Order

class CheckoutForm(forms.ModelForm):
    PAYMENT = [
        ('upi','UPI / Scanner'),
        ('netbanking','Net Banking'),
        ('card','Credit/Debit Card'),
        ('cod','Cash on Delivery')
    ]
    COUNTRIES = [('India','India'), ('United States','United States'), ('UK','United Kingdom'), ('Canada','Canada')]
    INDIAN_STATES = [
        ('','Select State'), ('Andhra Pradesh','Andhra Pradesh'), ('Arunachal Pradesh','Andhra Pradesh'), 
        ('Assam','Assam'), ('Bihar','Bihar'), ('Chhattisgarh','Chhattisgarh'), ('Goa','Goa'), 
        ('Gujarat','Gujarat'), ('Haryana','Haryana'), ('Himachal Pradesh','Himachal Pradesh'), 
        ('Jharkhand','Jharkhand'), ('Karnataka','Karnataka'), ('Kerala','Kerala'), 
        ('Madhya Pradesh','Madhya Pradesh'), ('Maharashtra','Maharashtra'), ('Manipur','Manipur'), 
        ('Meghalaya','Meghalaya'), ('Mizoram','Mizoram'), ('Nagaland','Nagaland'), 
        ('Odisha','Odisha'), ('Punjab','Punjab'), ('Rajasthan','Rajasthan'), 
        ('Sikkim','Sikkim'), ('Tamil Nadu','Tamil Nadu'), ('Telangana','Telangana'), 
        ('Tripura','Tripura'), ('Uttar Pradesh','Uttar Pradesh'), ('Uttarakhand','Uttarakhand'), 
        ('West Bengal','West Bengal'), ('Delhi','Delhi')
    ]
    
    payment_method = forms.ChoiceField(choices=PAYMENT, widget=forms.RadioSelect())
    card_number = forms.CharField(required=False, widget=forms.TextInput(attrs={'class':'form-input','placeholder':'0000 0000 0000 0000','maxlength':'19'}))
    card_expiry = forms.CharField(required=False, widget=forms.TextInput(attrs={'class':'form-input','placeholder':'MM/YY','maxlength':'5'}))
    card_cvv = forms.CharField(required=False, widget=forms.PasswordInput(attrs={'class':'form-input','placeholder':'***','maxlength':'4'}))
    card_name = forms.CharField(required=False, widget=forms.TextInput(attrs={'class':'form-input','placeholder':'Name on Card'}))
    bank_name = forms.ChoiceField(required=False, choices=[
        ('','Select Bank'),
        ('SBI','State Bank of India'),
        ('HDFC','HDFC Bank'),
        ('ICICI','ICICI Bank'),
        ('AXIS','Axis Bank'),
        ('KOTAK','Kotak Mahindra Bank'),
        ('PNB','Punjab National Bank'),
        ('BOB','Bank of Baroda'),
        ('CANARA','Canara Bank'),
        ('IDBI','IDBI Bank'),
        ('YES','Yes Bank'),
    ], widget=forms.Select(attrs={'class':'form-input'}))

    country = forms.ChoiceField(choices=COUNTRIES, initial='India', widget=forms.Select(attrs={'class':'form-input'}))
    state = forms.CharField(widget=forms.TextInput(attrs={'class':'form-input', 'list': 'state-list', 'placeholder': 'Select or type state'}))

    class Meta:
        model = Order
        fields = ('full_name','email','phone','address','address2','city','state','zip_code','country','notes','payment_method')
        widgets = {f: forms.TextInput(attrs={'class':'form-input'}) for f in ('full_name','email','phone','address','address2','city','zip_code')}
    def __init__(self,*a,user=None,**k):
        super().__init__(*a,**k)
        self.fields['notes'].widget = forms.Textarea(attrs={'class':'form-input','rows':3,'placeholder':'Delivery instructions...'})
        self.fields['address2'].required = False
        self.fields['phone'].required = False
        self.fields['notes'].required = False
        if user and user.is_authenticated:
            addr = user.addresses.filter(is_default=True).first() or user.addresses.first()
            if addr:
                self.initial.update({'full_name':addr.full_name,'address':addr.street,'address2':addr.street2,'city':addr.city,'state':addr.state,'zip_code':addr.zip_code,'country':addr.country})
            self.initial.setdefault('email', user.email)
            self.initial.setdefault('phone', user.phone)
