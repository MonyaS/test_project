from drf_yasg.utils import swagger_auto_schema
from rest_framework import generics
from rest_framework.response import Response

from apps.notifications.models import UserNotification
from apps.notifications.serializers import CreatingNotificationRequestSerializer


class CreateNotificationView(generics.GenericAPIView):
    @swagger_auto_schema(
        request_body=CreatingNotificationRequestSerializer,
        responses={200: "Status: ok"}
    )
    def post(self, request, product_id):
        body = CreatingNotificationRequestSerializer(data=request.data)
        body.is_valid(raise_exception=True)
        user = request.user
        not_obj, _ = UserNotification.objects.get_or_create(
            user=user,
            product_id=product_id,
            defaults={'tracking_price': body.validated_data["tracking_price"]}
        )
        not_obj.tracking_price = body.validated_data["tracking_price"]
        not_obj.save()
        return Response({"status": "ok"}, 200)
