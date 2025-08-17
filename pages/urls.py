from core.urls import path
from pages.views import index_view, contact_view

app_name = 'pages'

urlpatterns = [
    path('', index_view, name='about'),
    path('contact/', contact_view, name='contact'),
]