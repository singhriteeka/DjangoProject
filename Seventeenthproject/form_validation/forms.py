from django import forms
from django.core.exceptions import ValidationError

class Testform(forms.Form):
    name=forms.CharField(
        label='Enter your name:',
        widget=forms.TextInput(attrs={
            'placeholder':'Your name:...'
        }),
    )
    age=forms.IntegerField(
        label="Enter your Age..."
    )

    email=forms.EmailField(
        label="Enter your Email.."
    )

    def clean_name(self):
        name=self.cleaned_data.get('name','')

        if not name:
            raise forms.ValidationError("Name can't be Empty")
        
        elif not name[0].isupper():
            raise forms.ValidationError("Name must start with an uppercase letter.")

        # elif not name.strip().count('')==1:
        #     raise forms.ValidationError('Name should contain exactly 2 words ') 'words':unknown word

        elif len(name.strip().split()) != 2:
            raise forms.ValidationError("Name should contain exactly 2 words.")
        return name


    def clean_age(self):
        print('Cleaning the Age Field')
        age=self.cleaned_data.get('age')

        if age<18 or age>60:
            raise forms.ValidationError('Age should lie b/w 18 to 60')
        return age

    def clean_email(self):
        print('Cleaning Email')
        print('Both forms are:',forms.ValidationError is ValidationError )
        email=self.cleaned_data.get('email')

        if not email:
            raise forms.ValidationError("Email can't be empty...")

        elif not email.endswith('@gmail.com'):
            raise forms.ValidationError("Email should have '@gmail.com'")
        return email
        


