import re
import time
import random
import requests
import json
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

# -------- CONFIG --------
URLS = [
    "http://www.colegiopoliedro.com.br/",
    "https://www.sphereinternationalschool.com.br/",
    "https://www.colegioplanck.com.br/",
    "http://www.cnsa.com.br/",
    "http://www.colegioinspire.com.br/",
    "https://www.colegiodomboscosjc.com.br/",
    "http://www.colegiocrescer.com.br/",
    "http://www.escolamaximus.com.br/",
    "http://ccrdo.com/",
    "http://www.cocsjc.com.br/",
    "http://www.angloalante.com.br/",
    "https://ceejasjc.com.br/",
    "http://www.colegioanchietasjc.com.br/",
    "https://www.colegiosolare.com.br/",
    "http://www.institutosaojose.org.br/",
    "http://www.colegioeccos.com.br/",
    "https://colegioelo.sjc.br/",
    "http://www.colegiosaloni.com.br/",
    "https://veramagaldi.com.br/",
    "http://sjc.sp.gov.br/",
    "https://grilofalante2018.wixsite.com/escolagrilofalante",
    "http://www.colegiojoseense.com.br/",
    "http://saojosedoscampos.educacaoadventista.org.br/",
    "http://colegioevoluti.com/",
    "http://www.cecsjc.com.br/",
    "https://beacons.ai/glowschool",
    "http://www.maplebearsjc.com.br/",
    "http://www.walterfortunato.com.br/",
    "https://www.luceprima.com.br/",
    "https://colegioeducare.sjc.br/",
    "http://www.monteirolobato-sjc.com.br/",
    "http://www.teofilorezende.com.br/",
    "https://www.colegioastersjc.com/",
    "http://www.colegioprosseguir.com.br/",
    "http://www.elshadayescola.com.br/",
    "https://www.iguatemy.com.br/",
    "https://colegioelo.sjc.br/",
    "https://ecbr.org.br/",
    "http://www.objetivo-sjc.com.br/",
    "http://colegiomaterdei.net/sjc",
    "http://www.sjc.sp.gov.br/",
    "http://desjcampos.educacao.sp.gov.br/",
    "http://www.educacionaltransformar.com.br/",
    "http://www.educacao.sp.gov.br/cgrh/escolas/benedito-matarazzo-deputado/",
    "http://www.edinfantilmundomagico.com.br/",
    "https://escolaludere.com.br/",
    "https://www.colegiociclo.com.br/",
    "http://www.escolaopcaokids.com.br/web/",
    "http://www.colegiosunivap.com.br/",
    "http://www.moppe.com.br/",
    "http://cadieducacaoinfantil.com.br/",
    "http://www.educacao.sp.gov.br/cgrh/escolas/jose-mariotto-ferreira-major-aviador/",
    "http://www.escolapindorama.com/",
    "http://www.etecsjcampos.com.br/",
    "http://www.colegiomontessori.sjc.br/",
    "http://www.epicschool.com.br/",
    "https://www.emak.com.br/",
    "http://www.dataescolabrasil.inep.gov.br/",
    "http://www.educacao.sp.gov.br/cgrh/escolas/joaquim-de-moura-candelaria-professor/",
    "http://www.cocsjcsul.com.br/",
    "http://www.educacao.sp.gov.br/cgrh/escolas/joaquim-andrade-meirelles-professor/",
    "https://www.sjc.sp.gov.br/servicos/educacao-e-cidadania/ensino-fundamental/",
    "https://desjcampos.educacao.sp.gov.br/escolas-estaduais/",
    "http://www.colegiometron.com.br/",
    "https://colegioelo.sjc.br/kids/",
    "http://www.colegiojoseense.com.br/",
    "http://www.educacao.sp.gov.br/cgrh/escolas/maria-aparecida-verissimo-madureira-ramos-professora/",
    "http://www.eeimariadasdores.com.br/",
    "http://www.dataescolabrasil.inep.gov.br/dataEscolaBrasil/",
    "https://www.colegioeccos.com.br/",
    "http://www.sjc.sp.gov.br/",
    "http://www.colegiongeracao.com.br/",
    "http://www.educacao.sp.gov.br/cgrh/escolas/ana-herondina-soares-schychof-professora/",
    "http://www.escolaespaconatural.com/",
    "https://www.sp.senac.br/senac-sao-jose-dos-campos?utm_campaign=SJC_Institucional&utm_source=link&utm_medium=GoogleMeuNegocio&utm_content=linkunidade",
    "http://www.educacao.sp.gov.br/cgrh/escolas/edera-irene-pereira-de-oliveira-cardoso-professora/",
    "http://www.escolapindorama.com/",
    "http://www.dataescolabrasil.inep.gov.br/dataEscolaBrasil/",
    "http://www.educacao.sp.gov.br/cgrh/escolas/maria-dolores-verissimo-madureira-professora/",
    "http://sjc.sp.gov.br/",
    "http://www.escoladentedeleite.com.br/",
    "http://palhacinhopimpom.com.br/",
    "http://www.cephas.org.br/",
    "http://emefmariamelo.wordpress.com/",
    "https://colegioelo.sjc.br/ensino-medio/",
    "http://edenlar.org.br/",
    "http://www.educacao.sp.gov.br/cgrh/escolas/francisco-lopes-de-azevedo-professor/",
    "http://www.dataescolabrasil.inep.gov.br/dataEscolaBrasil/",
    "http://eicirandinha.com.br/",
    "http://www.sjc.sp.gov.br/",
    "https://musicalkids.my.canva.site/escola-de-musica-sao-jose-dos-campos",
    "http://www.escolaits.com.br/",
    "http://www.educacao.sp.gov.br/cgrh/escolas/euclides-bueno-miragaia/",
    "http://www.aerosjcampos.com.br/",
    "http://www.dataescolabrasil.inep.gov.br/dataEscolaBrasil/",
    "https://alphalumen.org.br/projects/projeto-escola/",
    "https://autoescolafranca.com.br/",
    "http://www.educacao.sp.gov.br/cgrh/escolas/mauricio-anisse-cury-doutor/",
    "https://microlinsf1.com.br/",
    "http://www.jesuseucaristico.com.br/",
    "https://www.influx.com.br/unidade/influx-sao-jose-dos-campos-vila-ema/",
    "http://www.sjc.sp.gov.br/",
    "http://www.educacao.sp.gov.br/cgrh/escolas/edewaldo-freitas-gaia-sant-ana-professor/",
    "https://biupeducacao.com/",
    "https://www.cna.com.br/sao-jose-dos-campos-esplanada",
    "http://www.unicursos.com.br/",
    "http://metodosuzukisjc.com.br/",
    "http://www.octaviodamatta.com/",
    "http://www.noctiluca.com.br/#escola",
    "http://www.educacao.sp.gov.br/secretarias/educacao-e-cidadania/"
]
MAX_SUBPAGES = 3
DELAY_RANGE = (2, 5)  # seconds between requests
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; EmailScraperBot/1.0; +https://example.com/bot)"
}

EMAIL_REGEX = re.compile(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+')

# -------- FUNCTIONS --------
def get_emails_from_html(html):
    """Extract emails from HTML (including hidden/script/style content)."""
    return set(re.findall(EMAIL_REGEX, html))

def get_links(soup, base_url):
    """Get internal links from page."""
    links = set()
    base_domain = urlparse(base_url).netloc
    for a in soup.find_all("a", href=True):
        href = a["href"]
        full_url = urljoin(base_url, href)
        if urlparse(full_url).netloc == base_domain:
            links.add(full_url)
    return list(links)

def scrape_url(url, visited):
    """Fetch a URL, extract emails, and return soup + found emails."""
    if url in visited:
        return None, set()
    visited.add(url)
    try:
        time.sleep(random.uniform(*DELAY_RANGE))
        resp = requests.get(url, headers=HEADERS, timeout=10)
        if "text/html" not in resp.headers.get("Content-Type", ""):
            return None, set()
        soup = BeautifulSoup(resp.text, "html.parser")
        emails = get_emails_from_html(resp.text)
        return soup, emails
    except requests.RequestException as e:
        print(f"[!] Error fetching {url}: {e}")
        return None, set()

def save_emails_live(emails_dict, filename="emails.json"):
    """Save current emails per domain to JSON file."""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(emails_dict, f, indent=2, ensure_ascii=False)

# -------- MAIN SCRAPER --------
def main():
    emails_by_domain = {}
    visited = set()

    for base_url in URLS:
        domain = urlparse(base_url).netloc
        print(f"[*] Scraping base URL: {base_url}")
        soup, emails = scrape_url(base_url, visited)
        if emails:
            print(f"    [+] Found {len(emails)} emails on base URL")
            emails_by_domain.setdefault(domain, set()).update(emails)
            # Save after each discovery
            save_emails_live({d: list(e) for d, e in emails_by_domain.items()})

        if soup:
            subpages = get_links(soup, base_url)[:MAX_SUBPAGES]
            for subpage in subpages:
                print(f"    -> Scraping subpage: {subpage}")
                subsoup, subemails = scrape_url(subpage, visited)
                if subemails:
                    print(f"        [+] Found {len(subemails)} emails on subpage")
                    emails_by_domain.setdefault(domain, set()).update(subemails)
                    save_emails_live({d: list(e) for d, e in emails_by_domain.items()})

    print(f"\n[+] Scraping complete. Total domains scraped: {len(emails_by_domain)}")
    save_emails_live({d: list(e) for d, e in emails_by_domain.items()})
    print("[+] Final result saved to emails.json")

if __name__ == "__main__":
    main()
