from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd


def coletar_dados_amazon(produto):
    options = Options()
    options.add_argument("--headless=new")  # Modo invisível
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        url = f"https://www.amazon.com.br/s?k={produto}"
        driver.get(url)

        # Espera até que os resultados estejam visíveis (máx 10 segundos)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[@data-component-type='s-search-result']"))
        )

        nomes, precos, links, avaliacoes = [], [], [], []

        resultados = driver.find_elements(By.XPATH, "//div[@data-component-type='s-search-result']")
        for item in resultados:
            try:
                nome = item.find_element(By.TAG_NAME, "h2").text
            except:
                nome = "N/A"

            try:
                preco = item.find_element(By.CLASS_NAME, "a-price-whole").text
            except:
                preco = "N/A"

            try:
                link = item.find_element(By.TAG_NAME, "a").get_attribute("href")
            except:
                link = "N/A"

            try:
                # Só busca avaliação DENTRO do item
                avaliacao = item.find_element(By.CLASS_NAME, "a-icon-alt").get_attribute("innerHTML")
            except:
                avaliacao = "N/A"

            nomes.append(nome)
            precos.append(preco)
            links.append(link)
            avaliacoes.append(avaliacao)

        df = pd.DataFrame({
            "Name": nomes,
            "Price": precos,
            "Link": links,
            "Rating": avaliacoes
        })

        df.to_excel("amazon_products.xlsx", index=False)

        return True

    except Exception as e:
        print("Error:", e)
        return False

    finally:
        driver.quit()
