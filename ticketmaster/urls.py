from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('save/', views.save_event, name='save_event'),
    path('saved/', views.saved_events, name='saved_events'),

    path('saved/<int:event_id>/edit/', views.edit_note, name='edit_note'),

    path('saved/<int:event_id>/delete/', views.delete_event, name='delete_event'),
]