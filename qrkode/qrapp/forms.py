from django import forms


class QRForm(forms.Form):
    text = forms.CharField(
        label='Текст / ссылка',
        max_length=255,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введите текст или ссылку'
        })
    )
    fg_color = forms.CharField(
        label='Цвет точек',
        max_length=7,
        initial='#000000',
        widget=forms.TextInput(attrs={
            'type': 'color',
            'class': 'form-control',
        })
    )
    bg_color = forms.CharField(
        label='Цвет фона',
        max_length=7,
        initial='#ffffff',
        widget=forms.TextInput(attrs={
            'type': 'color',
            'class': 'form-control',
        })
    )
    box_size = forms.IntegerField(
        label='Размер',
        min_value=5,
        max_value=20,
        initial=10,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
        })
    )
