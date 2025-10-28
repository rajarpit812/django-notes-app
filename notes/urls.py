# in notes/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.note_list, name='note_list'),

    # Add this line for the detail view:
    path('note/<int:pk>/', views.note_detail, name='note_detail'), 

    path('note/new/', views.note_create, name='note_create'),
    # R (List) - The homepage
    path('', views.note_list, name='note_list'), 

    # C (Create)
    path('note/new/', views.note_create, name='note_create'),

    # U (Update)
    path('note/<int:pk>/edit/', views.note_update, name='note_update'),

    # D (Delete)
    path('note/<int:pk>/delete/', views.note_delete, name='note_delete'),
    path('note/<int:pk>/pin/', views.toggle_pin, name='toggle_pin'),
    path('recycle-bin/', views.recycle_bin, name='recycle_bin'),
    path('note/<int:pk>/restore/', views.note_restore, name='note_restore'),
    path('note/<int:pk>/delete-permanent/', views.note_delete_permanent, name='note_delete_permanent'),
]