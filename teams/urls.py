from django.urls import path
from .views import TeamCreateView, TeamListView, TeamUpdateView

app_name = 'teams'

urlpatterns = [
    path('', TeamListView.as_view(), name="list"),
    path('create/', TeamCreateView.as_view(), name="create"),
    path('<int:pk>/update/', TeamUpdateView.as_view(), name="update"),
]
