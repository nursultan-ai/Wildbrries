from django.urls import path, include
from rest_framework import routers
from rest_framework.routers import DefaultRouter

from .views import (UserProfileViewSet, CategoryListAPIView,
                    SubCategoryListAPIView, ProductListAPIView, ProductDetailAPIView,
                    SubCategoryDetailAPIView,
                    ProductImageViewSet, ReviewViewSet, CategoryDetailAPIView, RegisterView, CustomLoginView,
                    LogoutView, CartViewSet, CartItemViewSet)


router = DefaultRouter()
router.register(r'users', UserProfileViewSet)
router.register(r'images', ProductImageViewSet)
router.register(r'review', ReviewViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('category/',CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/',CategoryDetailAPIView.as_view(), name='category_detail'),
    path('sub_category/',SubCategoryListAPIView.as_view(), name='subcategory_list'),
    path('sub_category/<int:pk>/',SubCategoryDetailAPIView.as_view(), name='sub_category_detail'),
    path('product/',ProductListAPIView.as_view(), name='product_list'),
    path('product/<int:pk>/',ProductDetailAPIView.as_view(), name='product_detail'),
    path('register/',RegisterView.as_view(), name='register'),
    path('login/',CustomLoginView.as_view(), name='login'),
    path('logout/',LogoutView.as_view(), name='logout'),
    path('cart/',CartViewSet.as_view(), name='cart_detail'),
    path('cart_items/',CartItemViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('cart_items/<int:pk>', CartItemViewSet.as_view({'put': 'update', 'delete': 'destroy'}))

]