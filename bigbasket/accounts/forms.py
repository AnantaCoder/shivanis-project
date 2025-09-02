from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CustomerCreationForm(UserCreationForm):
    """
    A form for creating new customers. We are adding fields for
    first name, last name, and email to the default form.
    """
    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('first_name', 'last_name', 'email',)

class SellerCreationForm(UserCreationForm):
    """
    A form for creating new sellers, which includes all the customer
    fields plus a required field for the business name.
    """
    business_name = forms.CharField(
        max_length=100, 
        required=True, 
        help_text="The legal name of your business."
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('first_name', 'last_name', 'email',)

