from django import forms

class TestFrom(forms.Form):
    college_name=forms.ChoiceField(
        choices=[
            ('lit','lakshya institute of technology'),
            ('iit','indian institute of technology'),
            ('nit','nalanda of technology'),
            ('kit','kalinga of technology'),
            ('others','others')
        ],widget=forms.Select(
            attrs={
                'id':'college_name'
            }
        ),label='select your college name'
    )

    other_college_name=forms.CharField(
        widget=forms.HiddenInput(
            attrs={
                'id':'other_college',
                'placeholder':'Please Give Our College Name'
            }
        ),required=False
    )