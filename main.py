from bs4 import BeautifulSoup
import requests
import sqlite3
from create_database import cria_tabela, registrar_produto

cria_tabela()

def busca_menus():
    try:
        busca_menus = requests.get(url_maeto, headers=headers, timeout=15)
        busca_menus.raise_for_status()
    except requests.RequestException as erro:
        print(f'Erro ao acessar {busca_menus}: {erro}')
        return []

    soup = BeautifulSoup(busca_menus.text, 'html.parser')
    menus_principais = soup.select('ul.main-menu.style1 > li.dropdown > a')

    urls_menus = []

    for menu in menus_principais:

        href = menu.get('href')
        if href and href.startswith('https://www.lojamaeto.com/'):
            urls_menus.append(href)

    if not urls_menus:
        print('Nenhum menu principal encontrado para coleta.')
    else: 
        print(f'Encontrei {len(urls_menus)} menus principais.')
        for url in urls_menus:
            print(url)

    return urls_menus

def remove_cifrao(valor):

    if not valor:
        return 0.0
    valor = valor.replace('R$', '').replace('.', '').replace(',', '.').replace(' ', '')

    try:
        return float(valor)
    except ValueError:
        return 0.0

def busca_infos_tecnicas(link, headers, sku):

    try:
        response = requests.get(f'https://www.lojamaeto.com{link}', headers=headers, timeout=15)
        response.raise_for_status()

    except requests.RequestException:
        print(f'Não foi possível coletar detalhes do produto {sku}.')
        return {}

    soup = BeautifulSoup(response.text, 'html.parser')
    tabela = soup.find('table', class_='table table-striped table-hover')

    informacoes = {}
    if tabela:
        for linha in tabela.find_all('tr'):
            nome = linha.find('td', class_='attribute-name')
            valor = linha.find('td', class_='attribute-value')
            if nome and valor:
                informacoes[nome.get_text(strip=True)] = valor.get_text(strip=True)

    return informacoes

filtro_do_usuario = input("Pesquise alguma informação do produto: ").strip()

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0 Safari/537.36'}
url_maeto = 'https://www.lojamaeto.com'

if filtro_do_usuario:
    url = [f'https://www.lojamaeto.com/search/?q={filtro_do_usuario}']
else:
    url = busca_menus()

for urls in url:
    print(f'Coletando produtos de: {urls}')

    try:
        html_menu = requests.get(urls, headers=headers, timeout=15)
        html_menu.raise_for_status()
    except requests.RequestException as erro:
        print(f'Erro ao acessar {urls}: {erro}')


    soup = BeautifulSoup(html_menu.text, 'html.parser')
    produtos_html = soup.find_all('div', class_ = 'item col-sm-4 col-lg-4 col-md-4 col-xs-6')

    if not produtos_html:
        print('Nenhum produto encontrado nessa página.')
        continue

    for div in produtos_html:  

        produto = div.find('div', class_ = 'product')
        if not produto:
            continue
    
        sku =  produto.get('data-sku', '').strip()
        titulo = produto.select_one('.product-list-name a').get_text(strip=True) if produto.select_one('.product-list-name a') else ''
        preco = produto.select_one('.box-price-to .to-price').get_text(strip=True) if produto.select_one('.box-price-to .to-price') else ''
        preco_pix = produto.select_one('.cash-payment-container .to-price').get_text(strip=True) if produto.select_one('.cash-payment-container .to-price') else ''
        parcelas_valor = produto.select_one('.installments-amount').get_text(strip=True) if produto.select_one('.installments-amount') else ''
        parcelas_num = produto.select_one('.installments-number').get_text(strip=True) if produto.select_one('.installments-number') else ''
        link = produto.select_one('.product-list-name a')['href'] if produto.select_one('.product-list-name a') else ''

        dados_produtos = {
            'SKU': sku,
            'Titulo': titulo,
            'Preco': remove_cifrao(preco),
            'Preco_Pix': remove_cifrao(preco_pix),
            'Valor_Parcela': remove_cifrao(parcelas_valor),
            'Numero_De_Parcelas': parcelas_num,
            'Informacoes_Tecnicas': busca_infos_tecnicas(link, headers, sku)
            }
        
        registrar_produto(dados_produtos)
        print(f'Produto(s) registrado(s): {dados_produtos.get("SKU")} - {dados_produtos.get("Titulo")}')
print('Fim do processo de Web Scraping...')