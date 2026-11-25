from django.contrib.auth import forms as auth_forms
from django.utils.translation import gettext_lazy as _
from django import forms
from accounts.models import Profile
from shop.models import ProductModel

class AdminPasswordChangeForm(auth_forms.PasswordChangeForm):
    error_messages={
        "password_incorrect":_("پسورد فعلی شما اشتباه وارد شده.لطفا تصحیح نمایید"),
        "password_mismatch":_("دو پسور جدید با یکدیگر مطابقت ندارند.")
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["old_password"].widget.attrs["class"] = "form-control text-center"
        self.fields["new_password1"].widget.attrs["class"] = "form-control text-center"
        self.fields["new_password2"].widget.attrs["class"] = "form-control text-center"
        self.fields["old_password"].widget.attrs["placeholder"] = "پسورد فعلی خود را وارد کنید"
        self.fields["new_password1"].widget.attrs["placeholder"] = "پسورد جدید خود را وارد کنید"
        self.fields["new_password2"].widget.attrs["placeholder"] = "پسورد جدید خود را مجددا وارد کنید"

class AdminProfileEditForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["first_name","last_name","image","phone_number"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['first_name'].widget.attrs['class'] = 'form-control'
        self.fields['first_name'].widget.attrs['placeholder'] = 'نام خود را وارد نمایید'
        self.fields['last_name'].widget.attrs['class'] = 'form-control '
        self.fields['last_name'].widget.attrs['placeholder'] = 'نام خانوادگی را وارد نمایید'
        self.fields['phone_number'].widget.attrs['class'] = 'form-control text-center'
        self.fields['phone_number'].widget.attrs['placeholder'] = 'شماره همراه را وارد نمایید'


class AdminProductForm(forms.ModelForm):
    class Meta:
        model = ProductModel
        fields = [
            "category",
            "title",
            "slug",
            "slug",
            "description",
            "stock",
            "status",
            "price",
            "discount_percent",
            "image"
        ]
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['title'].widget.attrs['class'] = 'form-control'
        self.fields['slug'].widget.attrs['class'] = 'form-control'
        self.fields['category'].widget.attrs['class'] = 'form-control '
        self.fields['image'].widget.attrs['class'] = 'form-control'
        self.fields['stock'].widget.attrs['class'] = 'form-control'
        self.fields['stock'].widget.attrs['type'] = 'number'
        self.fields['status'].widget.attrs['class'] = 'form-control'
        self.fields['discount_percent'].widget.attrs['class'] = 'form-control'
        self.fields['price'].widget.attrs['class'] = 'form-control'

        
    
