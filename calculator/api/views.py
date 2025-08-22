import json
from django.http import JsonResponse
from django.views import View


class BaseMathView(View):
    def parse_request(self, request):
        try:
            data = json.loads(request.body)
            a = data.get("A")
            b = data.get("B")
            if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
                return None, None, JsonResponse({"error": "A and B must be numbers"}, status=400)
            return a, b, None
        except Exception:
            return None, None, JsonResponse({"error": "Invalid JSON"}, status=400)


class AddView(BaseMathView):
    def post(self, request):
        a, b, error = self.parse_request(request)
        if error: return error
        return JsonResponse({"answer": a + b})


class SubtractView(BaseMathView):
    def post(self, request):
        a, b, error = self.parse_request(request)
        if error: return error
        return JsonResponse({"answer": a - b})


class MultiplyView(BaseMathView):
    def post(self, request):
        a, b, error = self.parse_request(request)
        if error: return error
        return JsonResponse({"answer": a * b})


class DivideView(BaseMathView):
    def post(self, request):
        a, b, error = self.parse_request(request)
        if error: return error
        if b == 0:
            return JsonResponse({"error": "Division by zero!"}, status=400)
        return JsonResponse({"answer": a / b})

