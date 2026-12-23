from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    employee_count = forms.ChoiceField(
        label="número de empregados",
        required=False,
        choices=[("", "Selecione"), ("ate-99", "Até 99"), ("100-499", "100 a 499"),
                 ("500-999", "500 a 999"), ("1000-mais", "1.000 ou mais")],
    )
    topic = forms.ChoiceField(
        label="tema principal",
        choices=[("", "Selecione um tema"), ("checkup", "Check-up Legal do S"),
                 ("diagnostico", "Diagnóstico Pertencer"), ("pcd", "Inclusão de PCD e cota"),
                 ("equidade", "Equidade salarial e diversidade"),
                 ("ambiente", "Assédio e discriminação"),
                 ("direitos", "Direitos humanos na cadeia"),
                 ("treinamento", "Treinamento ou palestra"), ("outro", "Outro")],
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["interest"].widget = forms.HiddenInput()
        self.fields["interest"].initial = "consultoria"
        self.fields["message"].required = False
        self.fields["message"].label = "conte o desafio"
        self.order_fields(["name", "email", "organization", "employee_count", "topic", "role", "phone", "message", "interest"])

    def save(self, commit=True):
        instance = super().save(commit=False)
        topic = dict(self.fields["topic"].choices)[self.cleaned_data["topic"]]
        employees = dict(self.fields["employee_count"].choices).get(self.cleaned_data["employee_count"], "")
        details = [f"Tema principal — {topic}"]
        if employees:
            details.append(f"Número de empregados — {employees}")
        details.append(self.cleaned_data["message"])
        instance.message = "\n".join(details).strip()
        if commit:
            instance.save()
        return instance

    class Meta:
        model = ContactMessage
        fields = ("name", "organization", "role", "email", "phone", "interest", "message")
        widgets = {
            "name": forms.TextInput(attrs={"autocomplete": "name"}),
            "organization": forms.TextInput(attrs={"autocomplete": "organization"}),
            "role": forms.TextInput(attrs={"autocomplete": "organization-title"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "phone": forms.TextInput(attrs={"type": "tel", "autocomplete": "tel"}),
            "message": forms.Textarea(attrs={"rows": 5}),
        }
