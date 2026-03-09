from django.urls import path

from apps.notifications.views import CreateNotificationView

# Create your views here.
urlpatterns = [
    # Auth tokens urls
    path(
        "create/<int:product_id>",
        CreateNotificationView.as_view(),
        name="create_notification",
    )
]
