# Automatizador de Relatórios PDF

Ferramenta de automação desenvolvida em Python que transforma dados brutos de arquivos CSV em relatórios PDF formatados, com gráficos e tabelas de resumo gerados automaticamente.

## Motivação

Processos manuais de geração de relatórios são lentos e propensos a erros. Este projeto automatiza esse fluxo — da leitura dos dados até a entrega do PDF final — sem intervenção humana, podendo ser agendado para rodar em intervalos definidos.

## O que o projeto faz

- Lê e valida arquivos CSV com dados de vendas
- Processa e agrega os dados usando pandas
- Gera gráficos de vendas por mês e receita por produto
- Monta um relatório PDF completo com tabela de resumo e gráficos
- Permite agendamento automático da geração (diário, semanal ou por minuto para testes)
- Toda a configuração é feita via arquivo YAML, sem necessidade de alterar o código

## Arquitetura

O projeto segue o princípio de separação de responsabilidades — cada módulo tem uma função clara e independente:

CSV → reader.py → processor.py → chart_builder.py → pdf_generator.py → PDF

- **reader.py** — leitura e validação do arquivo de entrada
- **processor.py** — agregação e cálculo dos dados com pandas
- **chart_builder.py** — geração dos gráficos com matplotlib
- **pdf_generator.py** — montagem do relatório final com reportlab
- **scheduler.py** — agendamento automático da execução
- **config.py** — leitura das configurações do arquivo YAML

## Tecnologias

| Biblioteca | Uso |
|---|---|
| pandas | Processamento e agregação dos dados |
| matplotlib | Geração dos gráficos |
| reportlab | Montagem do PDF |
| pyyaml | Leitura do arquivo de configuração |
| schedule | Agendamento automático |
| loguru | Registro de logs da execução |

## Como usar

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/pdf-report-automator
cd pdf-report-automator
```

### 2. Crie o ambiente virtual
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Configure o projeto
Edite o `config.yaml` com o caminho do seu CSV e preferências visuais:

```yaml
dados:
  caminho_csv: "data/vendas.csv"

relatorio:
  nome_arquivo: "relatorio_vendas.pdf"
  titulo: "Relatório de Vendas"

graficos:
  cor_barras_vertical: "#4C72B0"
  cor_barras_horizontal: "#DD8452"
```

### 5. Execute
```bash
python main.py
```

O relatório será gerado na pasta `output/`.

### 6. Agendamento automático (opcional)
```bash
python src/scheduler.py
```

## Estrutura do projeto

pdf-report-automator/

├── data/                  # CSVs de entrada

├── output/                # PDFs e gráficos gerados

├── src/

│   ├── reader.py          # Leitura dos dados

│   ├── processor.py       # Processamento com pandas

│   ├── chart_builder.py   # Geração de gráficos

│   ├── pdf_generator.py   # Montagem do PDF

│   ├── scheduler.py       # Agendamento automático

│   └── config.py          # Leitura do config.yaml

├── main.py

├── config.yaml

└── requirements.txt