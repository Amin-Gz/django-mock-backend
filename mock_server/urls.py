from django.contrib import admin
from django.urls import include, path
from rest_framework import routers, permissions
from users.views import users_viewset

# swagger imports
from drf_yasg import openapi
from drf_yasg.views import get_schema_view

schema_view = get_schema_view(
    openapi.Info(
        title="mock server api",
        default_version=1,
        description="api doc for mock server"
    ),
    public=True,
    permission_classes=[permissions.AllowAny]
)

router = routers.DefaultRouter()
router.register(r'users', users_viewset)

urlpatterns = [
    path("admin/", admin.site.urls),
    path('api/', include(router.urls)),
    path('doc/', schema_view.with_ui("swagger", cache_timeout=0), name="swagger-ui"),
    path("redock/", schema_view.with_ui("redoc", cache_timeout=0), name="redoc-ui")
]
