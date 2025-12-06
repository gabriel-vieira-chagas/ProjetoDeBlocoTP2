import asyncio
import aiohttp
import time
import re

async def obter_html(sessao: aiohttp.ClientSession, link: str) -> str:
    try:
        limite = aiohttp.ClientTimeout(total=10)
        async with sessao.get(link, timeout=limite) as resp:
            resp.raise_for_status()
            dados = await resp.text()
            print(f"[OK] Download finalizado: {link}")
            return dados
    except Exception as err:
        print(f"[ERRO] Falha ao conectar em {link}: {err}")
        return ""


async def analisar_conteudo(html_bruto: str, link: str) -> dict:
    if not html_bruto:
        return {"link": link, "estado": "falha", "contagem": 0, "tag_title": "N/A"}

    qtd_palavras = len(html_bruto.split())

    padrao_titulo = re.search(r'<title>(.*?)</title>', html_bruto, re.IGNORECASE | re.DOTALL)
    texto_titulo = "Título desconhecido"

    if padrao_titulo:
        texto_titulo = padrao_titulo.group(1).strip()[:50]

    return {
        "link": link,
        "estado": "concluido",
        "contagem": qtd_palavras,
        "tag_title": texto_titulo
    }


async def fluxo_completo_url(sessao, link):
    html = await obter_html(sessao, link)
    return await analisar_conteudo(html, link)


async def gerenciador_downloads(lista_sites: list):
    async with aiohttp.ClientSession() as sessao:
        trabalhos = [fluxo_completo_url(sessao, site) for site in lista_sites]

        coleta_final = await asyncio.gather(*trabalhos)
        return coleta_final


async def entry_point():
    alvos = [
        "https://www.wikipedia.org/",
        "https://www.python.org/",
        "https://www.mozilla.org/pt-BR/"
    ]

    print(f"Disparando solicitações para {len(alvos)} sites...")
    marca_inicio = time.time()

    relatorio = await gerenciador_downloads(alvos)

    duracao = time.time() - marca_inicio

    print("\n" + "=" * 40)
    print(f"RELATÓRIO FINAL (Tempo: {duracao:.3f}s)")
    print("=" * 40)

    for item in relatorio:
        print(f"Site: {item['link']}")
        print(f"Status: {item['estado'].upper()}")
        if item['estado'] == 'concluido':
            print(f" - Título extraído: {item['tag_title']}")
            print(f" - Total de palavras: {item['contagem']}")
        print("-" * 20)


if __name__ == "__main__":
    asyncio.run(entry_point())