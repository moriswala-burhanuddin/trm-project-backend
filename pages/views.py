from rest_framework import viewsets, mixins
from .models import HomePage, AboutPage
from .serializers import HomePageSerializer, AboutPageSerializer

class HomePageViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    """
    Returns the singleton HomePage instance.
    The list endpoint will return an array with one item (if it exists).
    """
    queryset = HomePage.objects.all()
    serializer_class = HomePageSerializer

class AboutPageViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = AboutPage.objects.all()
    serializer_class = AboutPageSerializer
