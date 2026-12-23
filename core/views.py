import re
from urllib.parse import quote, urlencode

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
        topic = self.request.GET.get("tema", "")
        topics = {label: value for value, label in ContactForm.base_fields["topic"].choices}
        if topic in topics:
            initial["topic"] = topics[topic]
        elif topic in ("Raio-X da Cota PCD", "Programa Inclusão PCD 360"):
            initial["topic"] = "pcd"
        elif topic == "Ambiente Respeitoso":
            initial["topic"] = "ambiente"
        return initial

    def get_context_data(self, **kwargs):
        return super().get_context_data(**kwargs, proposal=self.proposal)

    def form_valid(self, form):
        message = form.save(commit=False)
        message.is_proposal = self.proposal
        if not settings.CULTURA_USE_DATABASE:
            text = "\n".join([
                "Contato pelo site Cultura ESG", f"Nome — {message.name}",
                f"Empresa — {message.organization}", f"E-mail — {message.email}",
                f"Telefone — {message.phone}", f"Cargo — {message.role}", message.message,
            ])
            whatsapp = re.sub(r"\D", "", settings.CULTURA_CONTACT_WHATSAPP)
            if whatsapp:
                contact_url = f"https://wa.me/{whatsapp}?" + urlencode({"text": text})
            elif settings.CULTURA_CONTACT_EMAIL:
                contact_url = "mailto:" + settings.CULTURA_CONTACT_EMAIL + "?" + urlencode({
                    "subject": "Contato pelo site Cultura ESG", "body": text,
                }, quote_via=quote)
            else:
                form.add_error(None, "Os canais de contato estão em atualização. Tente novamente em breve.")
                return self.form_invalid(form)
            return self.render_to_response(self.get_context_data(form=form, prepared_contact=contact_url))
        message.save()
        confirmation = "Recebemos sua solicitação de proposta." if self.proposal else "Recebemos sua mensagem."
        messages.success(self.request, confirmation + " Obrigado pelo contato.")
        return redirect(self.request.path + "#formulario")


@api_view(["GET"])
@permission_classes([AllowAny])
def status(request):
    return Response({"projeto": "CULTURA ESG", "status": "ok"})
