from django import forms
from .models import PowerLine
from django.forms.widgets import DateInput

class PowerLineForm(forms.ModelForm):
    class Meta:
        model = PowerLine
        fields = ['name', 'voltage', 'condition', 'last_service', 'coordinates']
        widgets = {
            'last_service': DateInput(attrs={'type': 'date'}),
            'coordinates': forms.Textarea(attrs={
                'placeholder': 'Введите координаты в формате [[lat, lon], [lat, lon], ...]',
                'rows': 3
            }),
        }

    def clean_coordinates(self):
        data = self.cleaned_data['coordinates']
        import json
        try:
            coords = json.loads(data) if isinstance(data, str) else data
            if not all(isinstance(c, list) and len(c) == 2 for c in coords):
                raise forms.ValidationError("Неверный формат координат. Должен быть [[lat, lon], ...]")
        except Exception:
            raise forms.ValidationError("Неверный формат координат. Должен быть JSON.")
        return coords
