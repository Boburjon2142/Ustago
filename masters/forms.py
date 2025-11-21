from django import forms

from .models import MasterProfile, PortfolioImage, ServiceType


class MasterProfileForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["services"].queryset = ServiceType.objects.exclude(
            name__iexact="Tikuvchi"
        )

    class Meta:
        model = MasterProfile
        fields = ["phone", "services", "short_description", "location"]
        widgets = {
            "services": forms.CheckboxSelectMultiple,
            "short_description": forms.Textarea(attrs={"rows": 3}),
        }


class PortfolioImageForm(forms.ModelForm):
    class Meta:
        model = PortfolioImage
        fields = ["image"]


class ServiceTypeForm(forms.ModelForm):
    class Meta:
        model = ServiceType
        fields = ["name"]
