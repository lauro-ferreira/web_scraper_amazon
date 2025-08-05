## Web Scraper Amazon com Interface Gráfica

Projeto Python que utiliza **Selenium** para fazer web scraping de produtos na Amazon. A interface gráfica foi desenvolvida com **Tkinter**, permitindo que o usuário digite o nome de um produto, colete os dados e salve tudo em um arquivo `.xlsx` automaticamente.

---

### Funcionalidades

* Coleta os seguintes dados dos produtos da Amazon:

  * Nome
  * Preço
  * Link para o produto
  * Avaliação (estrelas)
* Salva os dados em um arquivo Excel
* Interface gráfica simples e intuitiva
* Executa o scraping em segundo plano, sem abrir o navegador (modo headless)

---

### Tecnologias utilizadas

* Python 3
* Selenium
* Tkinter
* Pandas
* Webdriver Manager

---

### Estrutura do Projeto

```
web_scraper_amazon/
│
├── utils/
│   └── coletar_dados.py      # Função que coleta os dados da Amazon
│   └── interface_grafica.py  # Interface gráfica com Tkinter
│
├── main.py                   # Arquivo de execução
├── amazon_products.xlsx      # Arquivo gerado com os dados coletados
└── README.md                 # Instruções
```

---

### ▶Como executar o projeto

1. Clone o repositório:

```bash
git clone https://github.com/seu-usuario/web_scraper_amazon.git
cd web_scraper_amazon
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

> Se não tiver um `requirements.txt`, instale manualmente:

```bash
pip install selenium pandas openpyxl webdriver-manager
```

3. Execute o programa:

```bash
python main.py
```

---

### Observações

* O scraping é feito apenas com os resultados da **primeira página** da Amazon.
* Em alguns casos, produtos sem preço ou avaliação serão marcados como `"N/A"`.

---
