#!/usr/bin/env python3

import sys
import requests
from bs4 import BeautifulSoup

def article_scraper(url):
    """
    Funkcja pobiera i wyświetla tekst artykułu z podanego adresu URL.
    """
    try:
        # Wysyłanie zapytania GET w celu pobrania strony
        response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
        response.raise_for_status()  # Sprawdzenie, czy zapytanie się powiodło

        # Parsowanie HTML za pomocą BeautifulSoup
        soup = BeautifulSoup(response.text, 'html.parser')

        # Wyszukiwanie tytułu artykułu (najczęściej w tagu <h1>)
        tytul = soup.find('h1')
        if tytul:
            print(f"--- TYTUŁ ---\n{tytul.get_text().strip()}\n")

        # Wyszukiwanie treści artykułu (najczęściej w tagach <p>)
        print("--- TREŚĆ ARTYKUŁU ---")
        paragrafy = soup.find_all('p')
        
        if not paragrafy:
            print("Nie znaleziono paragrafów (<p>) na tej stronie.")
            return

        for p in paragrafy:
            print(p.get_text().strip())

    except requests.exceptions.RequestException as e:
        print(f"Błąd podczas próby połączenia ze stroną: {e}")
    except Exception as e:
        print(f"Wystąpił nieoczekiwany błąd: {e}")

if __name__ == "__main__":
    # Sprawdzenie, czy podano URL jako argument
    if len(sys.argv) != 2:
        print("Użycie: python article_scraper.py <URL_ARTYKUŁU>")
        sys.exit(1)
    
    # Pobranie adresu URL z argumentów wiersza poleceń
    adres_url = sys.argv[1]
    article_scraper(adres_url)