from bs4 import BeautifulSoup
import requests


def parsing():
    # Без заголовков Pepper отдаст пустую страницу
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    url = 'https://www.pepper.ru/'

    page = requests.get(url, headers=headers)
    print(f"Статус ответа: {page.status_code}")

    soup = BeautifulSoup(page.text, "html.parser")
    towars = soup.find_all('article')
    print(f"Найдено блоков для анализа: {len(towars)}")

    for towar in towars:
        zag = towar.find('div', class_='custom-card-title')
        grad = towar.find('span', class_=lambda x: x and 'hotness_value_' in x)
        if zag:
            name = zag.text.strip()
            linc = zag.find('a')
            link = linc.get('href')

            gradus = grad.text.strip() if grad else "0°"

            print(f"Градус: {gradus}")
            print(f"Товар: {name}")
            print(f"Ссылка: {link}")
            print("-" * 40)
if __name__ == "__main__":
    parsing()