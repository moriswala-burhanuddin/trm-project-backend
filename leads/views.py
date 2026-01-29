from rest_framework import viewsets, mixins
from .models import ContactInquiry, WholesaleInquiry
from .serializers import ContactInquirySerializer, WholesaleInquirySerializer

class ContactInquiryViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    """
    Allow creation of Contact Inquiries.
    """
    queryset = ContactInquiry.objects.all()
    serializer_class = ContactInquirySerializer

class WholesaleInquiryViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    """
    Allow creation of Wholesale Inquiries.
    """
    queryset = WholesaleInquiry.objects.all()
    serializer_class = WholesaleInquirySerializer
