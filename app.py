from flask import Flask, render_template
from config import Config

app = Flask(__name__)
app.config.from_object(Config)


perfil = {
    "nome": "Gabriel S. Fernandes",
    "cargo": "Desenvolvedor Backend",
    "cidade": "Pelotas",
    "estado": "Rio Grande do Sul",
    "pais": "Brasil",
    "formacao": "Análise e Desenvolvimento de Sistemas",
    "instituicao": "URCAMP",
    "github": "https://github.com/gabrielsfernandesbra",
    "linkedin": "https://www.linkedin.com/in/gabrielsfernandesbra/",
    "email": "",
}


formacao = [
    {
        "titulo": "Análise e Desenvolvimento de Sistemas",
        "instituicao": "URCAMP",
        "local": "Bagé - RS",
        "tipo": "Graduação",
    }
]


cursos = []


habilidades = {
    "areas": [
        "Desenvolvimento Backend",
        "Desenvolvimento de APIs",
        "Web Services",
        "Lógica de programação",
        "Banco de dados",
        "Integração de sistemas",
        "Versionamento de código",
    ],

    "tecnologias": [
        "Python",
        "FastAPI",
        "Flask",
        "Django",
        "Java",
        "Spring Boot",
        "Git",
        "GitHub",
        "PostgreSQL",
        "Redes e Protocolos",
        "Segurança de Aplicações",
    ],
}


projetos = [
    {
        "numero": "01",
        "nome": "API de Agendamento",
        "descricao": (
            "API para gestão e agendamento de horários."
        ),
        "tecnologias": [
            "Python",
            "FastAPI",
            "API REST",
        ],
        "url": "https://github.com/gabrielsfernandesbra/api-rest-agendamento-python/",
    },

    {
        "numero": "02",
        "nome": "API de Verificação de Usuários",
        "descricao": (
            "API para checagem de nomes de usuários."
        ),
        "tecnologias": [
            "Java",
            "Spring Boot",
            "API REST",
        ],
        "url": "https://github.com/gabrielsfernandesbra/api-rest-username-java/",
    },
]


@app.route("/")
def inicio():
    return render_template(
        "index.html",
        perfil=perfil,
    )


@app.route("/sobre")
def sobre():
    return render_template(
        "sobre.html",
        perfil=perfil,
        formacao=formacao,
        cursos=cursos,
        habilidades=habilidades,
    )


@app.route("/projetos")
def lista_projetos():
    return render_template(
        "projetos.html",
        perfil=perfil,
        projetos=projetos,
    )


@app.route("/contato")
def contato():
    return render_template(
        "contato.html",
        perfil=perfil,
    )


@app.errorhandler(404)
def pagina_nao_encontrada(error):
    return render_template(
        "404.html",
        perfil=perfil,
    ), 404


@app.errorhandler(500)
def erro_interno(error):
    return render_template(
        "500.html",
        perfil=perfil,
    ), 500


@app.after_request
def adicionar_headers_seguranca(response):

    response.headers["X-Content-Type-Options"] = "nosniff"

    response.headers["X-Frame-Options"] = "SAMEORIGIN"

    response.headers["Referrer-Policy"] = (
        "strict-origin-when-cross-origin"
    )

    response.headers["Permissions-Policy"] = (
        "camera=(), microphone=(), geolocation=()"
    )

    return response


if __name__ == "__main__":
    app.run()
