import logging
import json
import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

URL = "https://pt.wikipedia.org/wiki/Flor"


def main():
    options = Options()
    # options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)

    try:
        driver.get(URL)
        logging.info(f"Acessando {URL}")
        driver.maximize_window()
        logging.info("Janela maximizada")

        time.sleep(5)
        logging.info("Esperando 5 segundos")

        title = driver.find_element(By.ID, "firstHeading").text
        logging.info(f"Título da página: {title}")

        paragraphs = driver.find_elements(
            By.CSS_SELECTOR, "#mw-content-text .mw-parser-output > p"
        )
        logging.info(f"Parágrafos encontrados: {len(paragraphs)}")


        data = {
            "title": title,
            "url": URL,
            "paragraphs": [p.text.strip() for p in paragraphs if p.text.strip()][:3],
        }
        logging.info(f"Dados extraídos: {data}")

        output_file = Path(__file__).with_name("saida.json")
        logging.info(f"Criando arquivo json para poder salvar os dados nele")
        output_file.write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        logging.info(f"Dados salvos em {output_file}")


        print(f"Arquivo salvo em: {output_file}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
