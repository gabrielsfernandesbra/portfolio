# Portfólio - Gabriel S. Fernandes

Portfólio profissional desenvolvido com Flask e Python.

## Tecnologias

- Python
- Flask
- HTML5
- CSS3
- Jinja2
- Gunicorn

## Executar localmente

Clone o repositório:

    git clone https://github.com/gabrielsfernandesbra.git/portfolio

Entre na pasta:

    cd portfolio

Crie o ambiente virtual:

    python -m venv .venv

Ative o ambiente virtual e instale as dependências:

    pip install -r requirements.txt

Configure as variáveis de ambiente:

    SECRET_KEY
    FLASK_ENVIRONMENT=development

Execute:

    python app.py

## Deploy

Aplicação preparada para deploy no Render utilizando Gunicorn.
