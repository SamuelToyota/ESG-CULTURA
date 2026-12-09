from django.conf import settings
from django.contrib import messages
from django.http import Http404
from django.shortcuts import redirect
from django.views.generic import DetailView, FormView, TemplateView
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .content import ADVANTAGES, METHOD_STEPS, PILLARS
from .forms import ContactForm
from .models import Experience, Indicator, Publication


class HomeView(TemplateView):
    template_name = "core/home.html"

    def get_context_data(self, **kwargs):
        indicators = Indicator.objects.filter(published=True)[:3] if settings.CULTURA_USE_DATABASE else ()
        return super().get_context_data(
            **kwargs,
            steps=METHOD_STEPS,
            advantages=ADVANTAGES,
            indicators=indicators,
        )


class PillarView(TemplateView):
    template_name = "core/pillar.html"

    def get_context_data(self, **kwargs):
        slug = kwargs["slug"]
        if slug not in PILLARS:
            raise Http404("Área de atuação não encontrada.")
        return super().get_context_data(**kwargs, pillar=PILLARS[slug])


class KnowledgeView(TemplateView):
    template_name = "core/knowledge.html"

    def get_context_data(self, **kwargs):
        publications = Publication.objects.filter(published=True) if settings.CULTURA_USE_DATABASE else ()
        grouped = {category: [] for category in Publication.Category}
        for publication in publications:
            grouped[publication.category].append(publication)
        return super().get_context_data(
            **kwargs,
            categories=[
                (category.value, category.label, entries)
                for category, entries in grouped.items()
            ],
        )


class PublicationView(DetailView):
    template_name = "core/publication.html"
    queryset = Publication.objects.filter(published=True)
    context_object_name = "publication"

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset if settings.CULTURA_USE_DATABASE else queryset.none()


class ExperiencesView(TemplateView):
    template_name = "core/experiences.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if settings.CULTURA_USE_DATABASE:
            context.update(
                cases=Experience.objects.filter(published=True),
                indicators=Indicator.objects.filter(published=True),
            )
        return context


class ContactView(FormView):
    template_name = "core/contact.html"
    form_class = ContactForm
    proposal = False

    def get_initial(self):
        initial = super().get_initial()
        interest = self.request.GET.get("interesse")
        if interest in PILLARS:
            initial["interest"] = interest
        return initial

    def get_context_data(self, **kwargs):
        return super().get_context_data(**kwargs, proposal=self.proposal)

    def form_valid(self, form):
        message = form.save(commit=False)
        message.is_proposal = self.proposal
        message.save()
        confirmation = "Recebemos sua solicitação de proposta." if self.proposal else "Recebemos sua mensagem."
        messages.success(self.request, confirmation + " Obrigado pelo contato.")
        return redirect(self.request.path + "#formulario")


@api_view(["GET"])
@permission_classes([AllowAny])
def status(request):
    return Response({"projeto": "CULTURA ESG", "status": "ok"})

