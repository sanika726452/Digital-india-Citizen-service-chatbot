import requests
from bs4 import BeautifulSoup

def scrape_pan_services():
    """
    Scrapes PAN-related information from Income Tax portal.
    """

    url = "https://www.incometax.gov.in/iec/foportal/"
    response = requests.get(url)
    soup = BeautifulSoup(response.content, "html.parser")

    paragraphs = soup.find_all("p")

    extracted_text = []
    for para in paragraphs:
        text = para.get_text(strip=True)
        if len(text) > 50:
            extracted_text.append(text)

    return "\n".join(extracted_text[:10])