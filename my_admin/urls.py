from django.urls import path
from . import views
#from . views import SignUpView


urlpatterns = [
    path('',views.home,name="home"),
    path("About",views.About,name="About"),
    path("Benefits",views.Benefits,name="Benefits"),
    path("Login_view",views.Login_view,name="Login_view"),
    path("Products", views.Products, name="Products"),
    path("Contact", views.Contact, name="Contact"),
    path("Sign_Up", views.Sign_Up, name="Sign_Up"),
    # path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    #------------------------------product------------------------
    path('all_products/', views.all_products, name='all_products'),

    path('add-product/', views.add_product, name='add_product'),
    path('edit-product/<int:product_id>/', views.edit_product, name='edit_product'),
    path('delete-product/<int:product_id>/', views.delete_product, name='delete_product'),

    #------------------------------------Customer----------------------------------
    path('all_customers/', views.all_customers, name='all_customers'),



]

