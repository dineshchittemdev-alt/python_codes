import requests
from bs4 import BeautifulSoup

def main():
    url = input("Enter URL to scrape: ").strip()
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    print("Page title:", soup.title.string if soup.title else "No title")
    print("
First 5 links:")
    for a in soup.find_all("a", href=True)[:5]:
        print(a["href"], "->", a.get_text(strip=True))

if __name__ == "__main__":
    main()
