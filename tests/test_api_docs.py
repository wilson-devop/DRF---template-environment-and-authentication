import json

from rest_framework.test import APIClient


class TestApiDocumentation:
    def setup_method(self):
        self.client = APIClient()

    def test_schema_endpoint_returns_openapi_json(self):
        response = self.client.get("/api/schema/")

        assert response.status_code == 200
        assert response["Content-Type"].split(";")[0] == "application/vnd.oai.openapi+json"
        assert response["Content-Disposition"].endswith('.json"')

        schema = json.loads(response.content)
        assert schema["openapi"].startswith("3.")
        assert "/api/v1/auth/login/" in schema["paths"]

    def test_documentation_ui_routes_render(self):
        swagger_response = self.client.get("/api/docs/")
        redoc_response = self.client.get("/api/redoc/")

        assert swagger_response.status_code == 200
        assert redoc_response.status_code == 200
        assert b"https://cdn.jsdelivr.net/npm/redoc@2.5.0/bundles/redoc.standalone.js" in redoc_response.content
