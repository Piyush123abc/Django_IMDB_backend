from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework import status
from rest_framework import generics
from user_app.api.serializer import RegistrationSerializer
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView

class LogoutView(APIView):
   
    def post(self, request):
        try:
            request.user.auth_token.delete()
        except (AttributeError, Token.DoesNotExist):
            return Response({"error": "Token not found or already deleted."}, status=status.HTTP_400_BAD_REQUEST)
        
        return Response({"message": "Logged out successfully."}, status=status.HTTP_200_OK)


class RegistrationView(generics.CreateAPIView):
    serializer_class =RegistrationSerializer
    permission_classes = [AllowAny]
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.save()  # This uses your custom save()

        # Generate or get token
        token, created = Token.objects.get_or_create(user=user)

        # Prepare custom response
        data = {
            'username': user.username,
            'email': user.email,
            'token': token.key
        }

        return Response(data, status=status.HTTP_201_CREATED)