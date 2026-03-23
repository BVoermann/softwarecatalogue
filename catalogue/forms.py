from django import forms


class ProductRequestForm(forms.Form):
    name = forms.CharField(
        max_length=200,
        label='Produktname',
        widget=forms.TextInput(
            attrs={
                'placeholder': 'z.B. Adobe Photoshop, MATLAB, …',
                'class': 'form-input',
                'autofocus': True,
            }
        ),
    )
