from django.shortcuts import render
from django.views.generic import TemplateView, UpdateView, ListView,DeleteView, CreateView
from accounts.models import UserType
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from dashboard.permissions import HasAdminAccessPermission
from django.contrib.auth import views as auth_views
from .forms import AdminPasswordChangeForm, AdminProfileEditForm
from django.contrib.messages.views import SuccessMessageMixin
from accounts.models import Profile
from django.contrib import messages 
from django.shortcuts import redirect
from django.core.exceptions import FieldError
from shop.models import ProductModel, ProductCategoryModel
from .forms import AdminProductForm

class AdminDashboardHomeView(LoginRequiredMixin,HasAdminAccessPermission,TemplateView):
    template_name = "dashboard/admin/home.html"

#--------------------------------------------------------------------------------------------------------

class AdminSecurityEditView(LoginRequiredMixin,HasAdminAccessPermission,
                            SuccessMessageMixin,auth_views.PasswordChangeView):
    
    template_name = "dashboard/admin/profile/security-edit.html"
    form_class = AdminPasswordChangeForm
    success_url = reverse_lazy("dashboard:admin:security-edit")
    success_message = "تغییر رمز عبور با موفقیت انجام شد"

#---------------------------------------------------------------------------------------------------------

class AdminProfileEditView(LoginRequiredMixin,HasAdminAccessPermission,
                            SuccessMessageMixin,UpdateView):
    template_name = "dashboard/admin/profile/profile-edit.html"
    form_class = AdminProfileEditForm
    success_url = reverse_lazy("dashboard:admin:profile-edit")
    success_message = "تغییر پروفایل با موفقیت انجام شد"

    def get_object(self, queryset = None):
        return Profile.objects.get(user=self.request.user)

#---------------------------------------------------------------------------------------------------------

class AdminProfileImageEditView(LoginRequiredMixin,HasAdminAccessPermission,
                            SuccessMessageMixin,UpdateView):
    http_method_names= ["post"]
    model = Profile
    fields =["image"]
    success_url = reverse_lazy("dashboard:admin:profile-edit")
    success_message = "تغییر پروفایل با موفقیت انجام شد"

    def get_object(self, queryset = None):
        return Profile.objects.get(user=self.request.user)

    def form_invalid(self, form):
        messages.error(self.request, "ارسال تصویر با مشکل مواجه شد")
        return redirect(self.success_url)

#------------------------------------------------------------------------------------------------------

class AdminProductListView(LoginRequiredMixin,HasAdminAccessPermission,ListView):
    template_name = "dashboard/admin/products/product-list.html"
    paginate_by = 10
        
    def get_paginate_by(self, queryset):
        return self.request.GET.get('page_size', self.paginate_by)
    
    def get_queryset(self):
        queryset = ProductModel.objects.all()
        if search_q:=self.request.GET.get("q"):
            queryset = queryset.filter(title__icontains=search_q)
        if category_id:=self.request.GET.get("category_id"):
            queryset = queryset.filter(category__id=category_id)
        if min_price:= self.request.GET.get("min_price"):
            queryset = queryset.filter(price__gte=min_price)
        if max_price:= self.request.GET.get("max_price"):
            queryset = queryset.filter(price__lte=max_price) 
        if order_by:= self.request.GET.get("order_by"):
            try:
                queryset = queryset.order_by(order_by)
            except FieldError:
                pass
        return queryset

    def get_context_data(self, **kwargs):
            context = super().get_context_data(**kwargs)
            context["total_items"] = self.get_queryset().count()
            context["categories"] = ProductCategoryModel.objects.all()
            return context

#---------------------------------------------------------------------------------------------------------
    
class AdminProductEditView(LoginRequiredMixin,HasAdminAccessPermission,SuccessMessageMixin,UpdateView):
    template_name = "dashboard/admin/products/product-edit.html"
    queryset = ProductModel.objects.all()
    form_class = AdminProductForm
    success_message = "ویرایش محصول با موفقیت انجام شد."

    def get_success_url(self):
        return reverse_lazy("dashboard:admin:product-edit",kwargs={"pk":self.object.pk})

#----------------------------------------------------------------------------------------------------------

class AdminProductDeleteView(LoginRequiredMixin,HasAdminAccessPermission,SuccessMessageMixin,DeleteView):
    template_name = "dashboard/admin/products/product-delete.html"
    queryset = ProductModel.objects.all()
    success_message = "حذف محصول با موفقیت انجام شد."
    success_url = reverse_lazy("dashboard:admin:product-list")

class AdminProductCreateView(LoginRequiredMixin,HasAdminAccessPermission,SuccessMessageMixin,CreateView):
    model = ProductModel
    template_name = "dashboard/admin/products/product-create.html"
    form_class = AdminProductForm
    success_url = reverse_lazy("dashboard:admin:product-list")
    success_message = "محصول با موفقیت ساخته شد."




    


    


    
    