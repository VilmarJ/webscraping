Web Scraping Loja Maeto - Coleta de produtos

 - O projeto visa realizar web scraping no site da Loja Maeto, coletando informações detalhadas dos produtos e armazenando-as em um banco de dados SQLite3. Tem como objetivo a posterior utilização dos dados.


Funcionalidades
 - Coleta automática das páginas dos produtos: Os produtos não são disponibilizados na tela inicial, portanto há uma função para identificar cada menu do site para vasculhar os produtos.
 - Busca dinâmica: o usuário pode digitar algum termo para filtrar um ou mais produtos, se não informar, o script irá fazer a coleta de todos os produtos.
 - Validação de dados numéricos (valores): valores monetários são transformados em floats, removendo o símbolo R$ e adequando-o para realizar possíveis calculos via banco de dados.
 - Cada produto possui em sua página uma tabela de Características, que são individuais por produto (cada produto possui sua característica), portanto elas estão sendo salvas em formado de JSON dentro do banco de dados.

Banco de dados
 - O banco escolhido foi o SQLite3
 - O SKU é a Primery Key, portanto não haverá inserção repetida de SKUs e um SKU nunca será nulo.
 - O produto atualiza de forma automática caso ele já exista no banco (optei por não criar uma validação e utilizar o recurso que o proprio banco de dados já oferece. Caso haja problemas com performance, podemos estudar a implementação de alguma validação).


Tecnologias utilizadas
 - Python 3.14
 - requests 
 - BeautifulSoup
 - SQLite3
 - JSON


Como executar o projeto:
1. Instalar as dependencias
 - pip install requests beautifulsoup4 sqlite3

2. Rodar o script:
 - python main.py

3. Input do usuário
 - O script vai pedir um termo de busca, pode ser inserido o SKU, Titulo, Marca, etc do produto.
 - Caso não informe nenhum termo de busca e pressionar ENTER, irá buscar todos os produtos da loja.
 - Caso o dado informado encontre um ou mais produtos, ambos serão inseridos ou atualizados no banco de dados.