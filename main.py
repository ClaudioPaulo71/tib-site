from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import httpx
import time
import asyncio

app = FastAPI()

# Montando a pasta estática corretamente
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

# Cache Simples para não estourar o limite da API do GitHub
GITHUB_CACHE = {"data": [], "last_updated": 0}
CACHE_DURATION = 3600  # 1 hora

async def get_github_projects():
    """Busca repositórios do GitHub com cache."""
    global GITHUB_CACHE
    
    if time.time() - GITHUB_CACHE["last_updated"] < CACHE_DURATION and GITHUB_CACHE["data"]:
        return GITHUB_CACHE["data"]
    
    url = "https://api.github.com/users/ClaudioPaulo71/repos?sort=updated&type=public"
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.get(url, timeout=5.0)
            if resp.status_code == 200:
                repos = resp.json()
                # Filtra apenas o que não é fork (opcional) e simplifica os dados
                projects = []
                for repo in repos:
                    if not repo.get("fork", False):  # Mostra apenas projetos originais
                        projects.append({
                            "name": repo["name"],
                            "description": repo["description"] or "No description provided.",
                            "language": repo["language"] or "Code",
                            "stars": repo["stargazers_count"],
                            "url": repo["html_url"]
                        })
                # Pega apenas os 6 primeiros
                GITHUB_CACHE["data"] = projects[:6]
                GITHUB_CACHE["last_updated"] = time.time()
                return GITHUB_CACHE["data"]
    except Exception as e:
        print(f"Erro ao buscar GitHub: {e}")
        return GITHUB_CACHE["data"] # Retorna cache antigo se der erro
    
    return []

@app.get("/{lang}", response_class=HTMLResponse)
async def read_root(request: Request, lang: str):
    projects = await get_github_projects()

    # Conteúdo simplificado para teste (podemos expandir depois)
    content = {
        "en": {
            "title": "TIB | Technologie & Investment Business",
            "hero_title": "Secure Systems Engineering & Strategic Innovation",
            "hero_sub": "Translating complex technical challenges into competitive global advantages.",
            "contact_btn": "Contact Us",
            
            # Serviços
            "serv_header": "What We Deliver",
            "serv_title": "High-Level Engineering",
            "serv_1_title": "Cybersecurity & GRC",
            "serv_1_desc": "Proactive protection strategies, vulnerability assessment (SentryPME), and governance for mission-critical assets.",
            "serv_2_title": "Systems Engineering",
            "serv_2_desc": "Architecture of high-availability infrastructures. From legacy banking systems to modern cloud deployments.",
            "serv_3_title": "Python & AI Solutions",
            "serv_3_desc": "Custom automation, data processing, and intelligent algorithms to scale your business logic.",
            
            # Projetos
            "proj_title": "Innovation Lab",
            "proj_desc": "At TIB, we don't just advise, we build. Explore our proprietary tools and open-source contributions.",
            "proj_btn": "View Repository",
            "proj_1_name": "SentryPME",
            "proj_1_desc": "Advanced network scanning and vulnerability detection tool written in Python.",
            "proj_2_name": "AutoFin Bot",
            "proj_2_desc": "Intelligent automation for financial data analysis and market API integration.",
            
            # Sobre / Liderança
            "about_header": "Leadership",
            "about_title": "Two Decades of Global Engineering",
            "about_bio": "Founded by Claudio Roberto de Paulo, TIB is born from the fusion of technical discipline and strategic vision. With a background leading projects at major players like Itautec and delivering across Brazil, Portugal, Poland, and the USA, Claudio brings a battle-tested methodology to Illinois.",
            "about_quote": "Our mission is not just to protect your systems, but to transform your infrastructure into a competitive advantage.",
            "linkedin_btn": "Connect on LinkedIn",
            
            # Footer
            "footer_call": "Ready to elevate your security?"
        },
        "pt": {
            "title": "TIB | Tecnologia e Negócios",
            "hero_title": "Engenharia de Sistemas Seguros e Inovação Estratégica",
            "hero_sub": "Traduzindo desafios técnicos complexos em vantagens competitivas globais.",
            "contact_btn": "Entre em Contato",
            
            # Serviços
            "serv_header": "O Que Entregamos",
            "serv_title": "Engenharia de Alto Nível",
            "serv_1_title": "Cibersegurança e GRC",
            "serv_1_desc": "Estratégias de proteção proativa, análise de vulnerabilidades (SentryPME) e governança para ativos críticos.",
            "serv_2_title": "Engenharia de Sistemas",
            "serv_2_desc": "Arquitetura de infraestruturas de alta disponibilidade. De sistemas bancários legados a implementações modernas em nuvem.",
            "serv_3_title": "Soluções em Python e IA",
            "serv_3_desc": "Automação personalizada, processamento de dados e algoritmos inteligentes para escalar sua lógica de negócios.",
            
            # Projetos
            "proj_title": "Laboratório de Inovação",
            "proj_desc": "Na TIB, não apenas aconselhamos, nós construímos. Explore nossas ferramentas proprietárias e contribuições open-source.",
            "proj_btn": "Ver Repositório",
            "proj_1_name": "SentryPME",
            "proj_1_desc": "Ferramenta avançada de escaneamento de rede e detecção de vulnerabilidades escrita em Python.",
            "proj_2_name": "AutoFin Bot",
            "proj_2_desc": "Automação inteligente para análise de dados financeiros e integração com APIs de mercado.",
            
            # Sobre / Liderança
            "about_header": "Liderança",
            "about_title": "Duas Décadas de Engenharia Global",
            "about_bio": "Fundada por Claudio Roberto de Paulo, a TIB nasce da fusão entre disciplina técnica e visão estratégica. Com passagens por grandes players como a Itautec e projetos entregues em múltiplos países (Brasil, Portugal, Polônia, EUA), Claudio traz para Illinois uma metodologia testada em ambientes de missão crítica.",
            "about_quote": "Nossa missão não é apenas proteger seus sistemas, mas transformar sua infraestrutura em uma vantagem competitiva.",
            "linkedin_btn": "Conecte-se no LinkedIn",
            
            # Footer
            "footer_call": "Pronto para elevar sua segurança?"
        }
    }
    data = content.get(lang, content["en"])
    return templates.TemplateResponse("index.html", {"request": request, "data": data, "lang": lang, "projects": projects})

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return await read_root(request, "en")
