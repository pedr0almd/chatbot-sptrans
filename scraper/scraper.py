from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

import json

PAGINAS = [
    "https://www.sptrans.com.br/perguntas-e-respostas/?sobre=bilhete-unico",
    "https://www.sptrans.com.br/perguntas-e-respostas/?sobre=tarifa-zero",
]

def executar_scraping():

    options = Options()
    # options.add_argument("--headless=new")
    options.binary_location = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    dados = []

    for url in PAGINAS:
        print(f"Raspando: {url}")
        driver.get(url)

        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "li.panel.panel-default")))

        itens = driver.find_elements(By.CSS_SELECTOR, "li.panel.panel-default")

        for item in itens:
            try:
                pergunta = item.find_element(By.CSS_SELECTOR, ".botao a").text.strip()
                resposta = item.find_element(By.CSS_SELECTOR, ".panel-body").get_attribute("innerText").strip()

                dados.append({
                    "pergunta": pergunta,
                    "resposta": resposta
                })

            except Exception as e:
                print("Erro no item:", e)

    driver.quit()

    with open("dados.json", "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)

    print(f"{len(dados)} itens salvos em dados.json")


if __name__ == "__main__":
    executar_scraping()