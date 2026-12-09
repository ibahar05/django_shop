
from django.views.generic import TemplateView, UpdateView,ListView, CreateView, DeleteView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from dashboard.permissions import HasCustomerAccessPermission
from django.contrib.auth import views as auth_views
from django.contrib.messages.views import SuccessMessageMixin
from .forms import CustomerPasswordChangeForm, CustomerProfileEditForm, UserAddressForm
from accounts.models import Profile
from django.contrib import messages 
from order.models import *
from django.core.exceptions import FieldError

class CustomerDasboardHomeView(LoginRequiredMixin,HasCustomerAccessPermission,TemplateView):
    template_name = "dashboard/customer/home.html"

class CustomerSecurityEditView(LoginRequiredMixin,HasCustomerAccessPermission,
                               SuccessMessageMixin,auth_views.PasswordChangeView):
    template_name =  "dashboard/customer/profile/security-edit.html"
    form_class = CustomerPasswordChangeForm
    success_url = reverse_lazy("dashboard:customer:security-edit")
    success_message = "تغییر رمز عبور با موفقیت انجام شد"


class CustomerProfileEditView(LoginRequiredMixin,HasCustomerAccessPermission,
                              SuccessMessageMixin,UpdateView):

    
    template_name =  "dashboard/customer/profile/profile-edit.html"
    form_class = CustomerProfileEditForm
    success_url = reverse_lazy("dashboard:customer:profile-edit")
    success_message = "تغییر پروفایل با موفقیت انجام شد"

    def get_object(self, queryset = None):
        return Profile.objects.get(user=self.request.user)


class CustomerProfileImageEditView(LoginRequiredMixin,HasCustomerAccessPermission,
                              SuccessMessageMixin,UpdateView):
    http_method_names = ["post"]
    model = Profile
    fields = ["image"]
    success_url = reverse_lazy("dashboard:customer:profile-edit")
    success_message = "تغییر تصویر پروفایل با موفقیت انجام شد"

    def get_object(self, queryset = None):
        return Profile.objects.get(user=self.request.user)

    def form_invalid(self, form):
        messages.error(self.request, "ارسال تصویر با مشکل مواجه شد")
        return redirect(self.success_url)

class CustomerAddressListView(LoginRequiredMixin,HasCustomerAccessPermission,
                              SuccessMessageMixin,ListView):

    template_name = "dashboard/customer/address/address-list.html"
    def get_queryset(self):
        queryset = UserAddressModel.objects.filter(user=self.request.user)
        if order_by := self.request.GET.get("order_by"):
            try:
                queryset = queryset.order_by(order_by)
            except FieldError:
                pass
        return queryset

class CustomerAddressCreateView(LoginRequiredMixin,HasCustomerAccessPermission,
                              SuccessMessageMixin,CreateView):
    template_name = "dashboard/customer/address/address-create.html"
    form_class = UserAddressForm
    success_message = "آدرس با موفقیت ساخته شد."

    def get_queryset(self):
        return UserAddressModel.objects.filter(user=self.request.user)

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("dashboard:customer:address-list")

class CustomerAddressEditView(LoginRequiredMixin,HasCustomerAccessPermission,
                              SuccessMessageMixin,UpdateView):

    template_name = "dashboard/customer/address/address-edit.html"
    form_class = UserAddressForm
    success_message = "آدرس با موفقیت ساخته شد."

    def get_success_url(self):
        return reverse_lazy("dashboard:customer:address-list")

    def get_queryset(self):
        return UserAddressModel.objects.filter(user=self.request.user)


class CustomerAddressDeleteView(LoginRequiredMixin,HasCustomerAccessPermission,SuccessMessageMixin,DeleteView):
    template_name = "dashboard/customer/address/address-delete.html"
    success_message = "حذف آدرس با موفقیت انجام شد."
    success_url = reverse_lazy("dashboard:customer:address-list")

    def get_queryset(self):
        return UserAddressModel.objects.filter(user=self.request.user)
    

        
    

    
    



    