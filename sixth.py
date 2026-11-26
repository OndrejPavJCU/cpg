import re
import sys
import requests


def download_url_and_get_all_hrefs(url):
    """
    Funkce stahne url predanou v parametru url pomoci volani response = requests.get(),
    zkontroluje navratovy kod response.status_code, ktery musi byt 200,
    pokud ano, najdete ve stazenem obsahu stranky response.content vsechny vyskyty
    <a href="url">odkaz</a> a z nich nactete url, ktere vratite jako seznam pomoci return
    """
    hrefs = []

    response = requests.get(url)
    if response.status_code != 200:
        print(f"Pri stahovani url {url} doslo k chybe {response.status_code}")
        sys.exit(1)

    html = response.content.decode("utf-8", errors="ignore")
    hrefs = re.findall(r'<a\s+[^>]*href="([^"]+)"', html)

    return hrefs


if __name__ == "__main__":
    try:
        url = sys.argv[1]

        odkazy = download_url_and_get_all_hrefs(url)
        print(odkazy)

    except IndexError:
        print("Chyba: Chybi parametr URL")
    except Exception as e:
        print(f"Program skoncil chybou: {e}")