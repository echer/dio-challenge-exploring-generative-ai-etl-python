# Explorando IA Generativa em um Pipeline ETL com Python

Projeto desenvolvido como parte do desafio da DIO para praticar Ciência de Dados e Python por meio de um fluxo **ETL**: Extração, Transformação e Carregamento.

O objetivo é demonstrar como os dados percorrem cada etapa do processo. Neste caso, o programa lê dados de usuários, cria uma mensagem personalizada sobre investimentos para cada um e grava o resultado em um novo arquivo CSV.

## Contexto do desafio

O laboratório original usava a API da Santander Dev Week como fonte de dados. Como APIs públicas podem ficar indisponíveis, este projeto segue a alternativa baseada em CSV completo: os dados necessários já estão no arquivo de entrada, sem depender de uma API externa.

Além disso, a geração de mensagens usa um **mock local** em vez de uma API de IA paga. Assim, o pipeline pode ser estudado e executado sem chave de API, créditos ou conexão com serviços externos.

## Fluxo ETL

| Etapa | Implementação |
| --- | --- |
| Extract (Extração) | Lê os usuários do arquivo `SDW2023.csv` com Pandas. |
| Transform (Transformação) | A função `generate_ai_news` cria uma mensagem de incentivo a investimentos para cada usuário. |
| Load (Carregamento) | Salva os dados enriquecidos em `SDW2023_out.csv`. |

O arquivo de saída inclui duas novas colunas:

- `news_icon`: URL do ícone da notícia.
- `news_description`: mensagem gerada para o usuário.

## Estrutura

```text
.
├── main.py             # Pipeline ETL
├── SDW2023.csv         # Dados de entrada
├── requirements.txt    # Dependências do projeto
└── SDW2023_out.csv     # Arquivo gerado após a execução
```

## Como executar

Pré-requisitos: Python 3 e `pip`.

```bash
python3 -m pip install -r requirements.txt
python3 main.py
```

Ao final, será criado o arquivo `SDW2023_out.csv` no mesmo diretório do projeto.

## Exemplo de transformação

Para um usuário chamado `Pyterson`, o mock gera uma mensagem como:

> Pyterson, invista hoje para construir um futuro financeiro mais tranquilo.

## Tecnologias

- Python 3
- Pandas

## Melhorias futuras

- Substituir o mock por uma API de IA quando houver uma credencial disponível.
- Validar dados ausentes ou inválidos no CSV de entrada.
- Criar testes automatizados para a função de transformação.
