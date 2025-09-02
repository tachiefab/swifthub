from django.urls import path
from .views import TeamCreateView, TeamListView

app_name = 'teams'

urlpatterns = [
    path('', TeamListView.as_view(), name="list"),
    path('create/', TeamCreateView.as_view(), name="create"),
]
