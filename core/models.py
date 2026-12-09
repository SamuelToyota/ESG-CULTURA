from django.db import models


class ContactMessage(models.Model):
    class Interest(models.TextChoices):
        PEOPLE = "pessoas", "Pessoas"
        SUSTAINABILITY = "sustentabilidade", "Sustentabilidade"
        GOVERNANCE = "governanca", "Governança"
        CONSULTING = "consultoria", "Consultoria e treinamento"
        OTHER = "outros", "Outros assuntos"

    name = models.CharField("nome completo", max_length=150)
    organization = models.CharField("empresa ou organização", max_length=150)
    role = models.CharField("cargo ou função", max_length=120, blank=True)
    email = models.EmailField("e-mail profissional")
    phone = models.CharField("telefone ou WhatsApp", max_length=30, blank=True)
    interest = models.CharField("área de interesse", max_length=30, choices=Interest.choices)
    message = models.TextField("mensagem", max_length=3000)
    is_proposal = models.BooleanField("solicitação de proposta", default=False)
    received_at = models.DateTimeField("recebida em", auto_now_add=True)

    class Meta:
        ordering = ["-received_at", "-pk"]
        verbose_name = "mensagem de contato"
        verbose_name_plural = "mensagens de contato"

    def __str__(self):
        return f"{self.name} — {self.organization}"


class Publication(models.Model):
    class Category(models.TextChoices):
        ARTICLES = "artigos", "Artigos e análises"
        MATERIALS = "publicacoes", "Publicações e materiais técnicos"
        VIDEOS = "videos", "Vídeos e entrevistas"
        NEWS = "noticias", "Notícias e eventos"

    title = models.CharField("título", max_length=200)
    slug = models.SlugField("endereço", max_length=200, unique=True)
    category = models.CharField("categoria", max_length=20, choices=Category.choices)
    summary = models.CharField("resumo", max_length=300)
    body = models.TextField("conteúdo", blank=True)
    link = models.URLField("link complementar", blank=True)
    published = models.BooleanField("publicado", default=False)
    created_at = models.DateTimeField("criado em", auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-pk"]
        verbose_name = "publicação"
        verbose_name_plural = "publicações"

    def __str__(self):
        return self.title


class Experience(models.Model):
    title = models.CharField("projeto", max_length=180)
    organization = models.CharField("organização autorizada para divulgação", max_length=150, blank=True)
    challenge = models.TextField("desafio")
    approach = models.TextField("soluções e ações")
    outcome = models.TextField("resultados e aprendizados")
    published = models.BooleanField("publicado", default=False)

    class Meta:
        ordering = ["-pk"]
        verbose_name = "caso de experiência"
        verbose_name_plural = "casos de experiência"

    def __str__(self):
        return self.title


class Indicator(models.Model):
    value = models.CharField("valor", max_length=25)
    label = models.CharField("legenda", max_length=100)
    position = models.PositiveIntegerField("ordem", default=0)
    published = models.BooleanField("publicado", default=False)

    class Meta:
        ordering = ["position", "pk"]
        verbose_name = "indicador"
        verbose_name_plural = "indicadores"

    def __str__(self):
        return f"{self.value} {self.label}"

