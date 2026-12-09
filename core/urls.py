from django.conf import settings
from django.urls import path
from django.views.generic import TemplateView

from .content import METHOD_STEPS
from .views import (
    ContactView, ExperiencesView, HomeView, KnowledgeView, PillarView,
    PublicationView, status,
)

app_name = "core"
if settings.CULTURA_USE_DATABASE:
    contact_view = ContactView.as_view()
    proposal_view = ContactView.as_view(proposal=True)
else:
    contact_view = TemplateView.as_view(template_name="core/contact.html")
    proposal_view = TemplateView.as_view(template_name="core/contact.html", extra_context={"proposal": True})

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("quem-somos/", TemplateView.as_view(template_name="core/about.html"), name="about"),
    path("solucoes/", TemplateView.as_view(template_name="core/solutions.html"), name="solutions"),
    path("solucoes/<slug:slug>/", PillarView.as_view(), name="pillar"),
    path(
        "metodologia/",
        TemplateView.as_view(template_name="core/methodology.html", extra_context={"steps": METHOD_STEPS}),
        name="methodology",
    ),
    path("conteudos/", KnowledgeView.as_view(), name="knowledge"),
    path("conteudos/<slug:slug>/", PublicationView.as_view(), name="publication"),
    path("experiencia-e-resultados/", ExperiencesView.as_view(), name="experiences"),
    path("contato/", contact_view, name="contact"),
    path("contato/proposta/", proposal_view, name="proposal"),
    path("privacidade/", TemplateView.as_view(template_name="core/privacy.html"), name="privacy"),
    path("acessibilidade/", TemplateView.as_view(template_name="core/accessibility.html"), name="accessibility"),
    path("api/status/", status, name="status"),
]

