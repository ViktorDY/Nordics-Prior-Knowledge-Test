from . import views 
from django.urls import path
urlpatterns = [
    
    path('api/form_data/', views.form_data, name='form_data'),
    path('api/general_results/',views.general_results,name = 'general_results'),
    path('api/topic_results/',views.topic_results,name = 'topic_results'),
    path('api/background_info/',views.background_info,name = 'background_info'),
    path('',views.hello_world,name = 'hello_world' ),
    path('api/countries_and_years/',views.countries_and_years, name = 'countries_and_years')
    
]