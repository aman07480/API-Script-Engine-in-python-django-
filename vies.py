# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import APIScript
from .script_engine import execute_script

class ScriptDrivenAPIView(APIView):
    def get(self, request):
        script = APIScript.objects.get(name="dynamic_discount", active=True)

        context = {
            "user": request.user,
            "request": request,
        }

        result = execute_script(script.code, context)
        return Response(result)
