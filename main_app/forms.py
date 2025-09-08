from django import forms
from .models import Product, Category


class ProductForm(forms.ModelForm):
    
    error_css_class = "is-invalid"
    required_css_class = "is-required"

    class Meta:
        model = Product
        fields = ["name", 'price_in_cents', 'in_stock','created_date', 'category']

        labels = {
            "name": "Product name",
            "price_in_cents": "Price (in cents)",
        }

        error_messages = {
            "name": {
                "required": "Please enter a product name.",
                "max_length": "Keep it short, please.",
            },
        }
        widgets = {
            # HTML5 date + consistent parsing (see §2)
            "created_date": forms.DateInput(attrs={"type": "date"}),
        }
        


    def clean_price_in_cents(self):
        price_in_cents = self.cleaned_data['price_in_cents']
        # Add any validation logic here if needed
        return price_in_cents

    def clean_name(self):
        name = self.cleaned_data['name']
        if name == 'mamadu':
            self.add_error("name", "Name cannot be 'not du' if price < 100.")
            raise forms.ValidationError('No Mamadus')

        return name
    
    def clean(self):
        cleaned_form = super().clean()
        print(cleaned_form)
        if cleaned_form.get('name') =='not du' and cleaned_form.get('price_in_cents')< 100:
            raise forms.ValidationError('You are a du and make less than 100, I dont believe you')




class GeneralForm(forms.Form):
    first_name = forms.CharField(
        max_length=200,
        min_length=10,
        required=True,
        label='mamadu-name222',
        initial='Already Filled Out Name',
        strip=True,
        # disabled=True,
        error_messages={
            "required": "This field cannot be left empty",
            "min_length": "Too short!",
            
        },
        widget=forms.TextInput(
            attrs={"placeholder": "First Name",
                   "class":"mamadu-class-element"}
            )  # <- aligned properly
    )

    age = forms.IntegerField(
        max_value=100,
        min_value=1,
        required=False,
        label='Big Mamadu Age',
        initial="s"
    )




from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

User = get_user_model()

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields






class CategoryForm(forms.ModelForm):
    
    class Meta:
        model = Category
        fields = ["name"]

        labels = {
            "name": "Product name"
        }


        widgets = {
            # HTML5 date + consistent parsing (see §2)
            "name": forms.Textarea(attrs={"class": "mamadu-category", 'cols':'100'}),
        }
        

