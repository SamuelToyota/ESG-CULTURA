import re

from django.conf import settings

from .content import PILLARS


def institution(request):
    whatsapp = re.sub(r"\D", "", settings.CULTURA_CONTACT_WHATSAPP)
    phone = re.sub(r"[^+\d]", "", settings.CULTURA_CONTACT_PHONE)
    return {
        "contact_form_enabled": bool(settings.CULTURA_USE_DATABASE or whatsapp or settings.CULTURA_CONTACT_EMAIL),
        "contact_uses_database": settings.CULTURA_USE_DATABASE,
        "pillars": PILLARS,
        "contact_email": settings.CULTURA_CONTACT_EMAIL,
        "contact_phone": settings.CULTURA_CONTACT_PHONE,
        "contact_phone_uri": phone,
        "contact_whatsapp": f"https://wa.me/{whatsapp}" if whatsapp else "",
        "contact_linkedin": settings.CULTURA_CONTACT_LINKEDIN,
        "contact_instagram": settings.CULTURA_CONTACT_INSTAGRAM,
        "institutional_video": settings.CULTURA_INSTITUTIONAL_VIDEO,
    }
