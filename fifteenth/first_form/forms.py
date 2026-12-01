from django import forms

class TestForm(forms.Form):
    name=forms.CharField()
    age=forms.IntegerField()
    email=forms.EmailField()
    float_field=forms.FloatField()
    decimal_field=forms.DecimalField(max_digits=6,decimal_places=2)

    Choice_field=forms.ChoiceField( choices=[
        ('itm','Bsc.itm'),
        ('bca','Bca'),
        ('cs','Bsc.cs')
    ], required=False)

    multiple_choice_field=forms.MultipleChoiceField(
        choices=[
            ('c','c programming'),
            ('python','python programming'),
            ('java','java programming'),
            ('cpp','c++ programming')
        ],
        widget=forms.CheckboxSelectMultiple()
    )

    semester=forms.TypedChoiceField(
        choices=[
            ('1','first semester'),
            ('2','second semester'),
            ('3','third semester'),
            ('4','fourth semester')
        ],
            coerce=int
    )

    Slug_field=forms.SlugField()
    UUID_field=forms.UUIDField()
    Url_field=forms.URLField()

    Ip_address=forms.GenericIPAddressField()
    boolean_field=forms.BooleanField()
    null_boolean_field=forms.NullBooleanField()
    date_field=forms.DateField(
        widget=forms.DateInput
        (attrs={
            'type':'date'
        })
    )
    time_field=forms.TimeField(
        widget=forms.TimeInput
        (attrs={
            'type':'time'
        })
    )
    date_time_field=forms.DateTimeField(
        widget=forms.DateTimeInput(
            attrs={
                'type':'datetime-local'
            })
    )


