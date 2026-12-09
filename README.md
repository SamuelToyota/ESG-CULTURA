# CULTURA ESG

Site institucional da CULTURA ESG com Django, Django REST Framework, HTML, CSS e JavaScript.

## Executar no Windows

Com o ambiente já configurado, dê dois cliques em `iniciar.cmd`.
Acesse http://127.0.0.1:8765/. Use Ctrl+C no terminal para encerrar.

Após copiar o projeto para outra pasta, execute `configurar.cmd` antes de iniciar.
Esse comando cria o ambiente virtual, instala as dependências e aplica as migrações.
Requer Python 3.11. Reutiliza as dependências locais verificadas quando disponíveis;
caso contrário, precisa de acesso ao índice de pacotes para instalá-las.

## Estrutura

- `config/`: configurações, URLs, ASGI e WSGI.
- `core/`: páginas, rotas, modelos e futuras funcionalidades.
- `templates/base.html`: estrutura HTML compartilhada.
- `templates/core/home.html`: página inicial.
- `static/css/style.css`: estilos.
- `static/js/main.js`: interações.
- `static/images/`: imagens do projeto.
- `media/`: arquivos enviados futuramente.
- `.env`: configurações locais e chave secreta; não versionar.
- `requirements.txt`: dependências aceitas.
- `requirements-local.txt`: versões exatas verificadas nesta máquina.

## Endereços

| Endereço | Finalidade |
| --- | --- |
| `/` | Página inicial |
| `/quem-somos/` | Consultoria e perfil dos sócios |
| `/solucoes/` | Soluções de Pessoas, Sustentabilidade e Governança |
| `/metodologia/` | Etapas da consultoria |
| `/conteudos/` | Artigos, publicações, vídeos e notícias |
| `/experiencia-e-resultados/` | Casos e indicadores publicados |
| `/contato/` | Formulário de contato |
| `/contato/proposta/` | Solicitação de proposta comercial |
| `/admin/` | Administração do Django |
| `/api/status/` | Status público em JSON com DRF |

O banco inicial é SQLite. As tabelas padrão do Django já foram criadas.
Nenhum usuário ou senha de administrador foi definido. Para criar seu acesso:

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
```

## Conteúdo e atendimento

- Os formulários confirmam o recebimento na página e registram as solicitações em **Mensagens de contato** no painel administrativo. O campo **Solicitação de proposta** identifica os pedidos comerciais.
- Cadastre publicações, casos e indicadores no painel e marque **Publicado** quando estiverem prontos para exibição. A página inicial mostra até três indicadores publicados na ordem configurada.
- Configure os canais oficiais e a URL do vídeo institucional copiando as variáveis `CULTURA_*` de `.env.example` para o seu `.env`. Enquanto esses dados estiverem vazios, os canais ficam ocultos e o segundo botão da página inicial leva ao formulário.

## Fotografias

O banner de abertura usa a ilustração da primeira versão do site.
A fotografia ilustrativa da metodologia é de [Yan Krukau](https://www.pexels.com/photo/7693721/) e é usada sob a [licença do Pexels](https://www.pexels.com/license/).

## Publicar no Render

`render.yaml` define um único serviço web no plano Free. Conecte o repositório
ao Render como um Blueprint. O build instala as dependências de produção e
coleta os arquivos estáticos. O Render gera a chave secreta e informa ao Django
o endereço público do serviço.

A publicação funciona sem banco de dados. As páginas institucionais e a
publicação do livro ficam disponíveis. O contato online mostra os canais que
forem configurados nas variáveis `CULTURA_*` do serviço. Formulários,
administração e conteúdo cadastrado no SQLite estão disponíveis localmente.

Para um domínio próprio, acrescente o domínio a `DJANGO_ALLOWED_HOSTS` no
serviço e configure-o no painel do Render.

## Comandos úteis

```powershell
.\.venv\Scripts\python.exe manage.py runserver
.\.venv\Scripts\python.exe manage.py makemigrations
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py check
```

A configuração usa português do Brasil e o fuso `America/Sao_Paulo`.
Novas APIs exigem autenticação por padrão; `/api/status/` é público explicitamente.
