# Análise Inteligente de Atendimentos com IA

## 📋 Sobre o Projeto

Este projeto tem como objetivo transformar conversas de suporte em informações estratégicas para tomada de decisão.

Através da utilização de Python, Inteligência Artificial e Business Intelligence, os atendimentos são processados, classificados e analisados automaticamente, permitindo identificar os principais motivos de contato dos clientes, problemas recorrentes, gargalos operacionais e oportunidades de melhoria.

O projeto foi desenvolvido para substituir análises manuais de tickets e chamados, proporcionando uma visão consolidada dos assuntos tratados pelo suporte.

---

## 🎯 Objetivos

* Identificar os principais motivos de contato dos clientes.
* Classificar automaticamente os atendimentos por categoria.
* Detectar problemas recorrentes no sistema.
* Mapear solicitações de correção e investigação.
* Medir indicadores operacionais do suporte.
* Gerar insumos para dashboards gerenciais.
* Apoiar decisões relacionadas a produto, suporte e treinamento.

---

## ⚙️ Como Utilizar

### 1. Clonar o Projeto

```bash
git clone <url-do-repositorio>
cd analise-atendimentos-ia
```

---

### 2. Criar Ambiente Virtual

```bash
python -m venv .venv
```

Ativar ambiente:

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / Mac**

```bash
source .venv/bin/activate
```

---

### 3. Instalar Dependências

```bash
pip install -r requirements.txt
```

---

### 4. Configurar a Chave da OpenAI

Criar um arquivo `.env` na raiz do projeto:

```env
OPENAI_API_KEY=sua_chave_aqui
```

O arquivo `.env` não deve ser compartilhado ou enviado para repositórios públicos.

---

### 5. Adicionar os Dados de Entrada

Inserir as planilhas de atendimento na pasta:

```text
data/raw/
```

Exemplo:

```text
data/raw/
└── atendimentos.xlsx
```

---

### 6. Executar os Notebooks

A execução deve seguir a ordem abaixo.

#### Etapa 1 - Tratamento dos Dados

Notebook:

```text
notebooks/01_analise_inicial.ipynb
```

Responsável por:

* Importar os dados brutos.
* Limpar informações inconsistentes.
* Consolidar atendimentos.
* Gerar tabelas auxiliares.

Arquivos gerados:

```text
df_atendimentos.xlsx
df_mensagens.xlsx
df_atendimentos_negativo.xlsx
df_mensagens_negativo.xlsx
```

---

#### Etapa 2 - Classificação com IA

Notebook:

```text
notebooks/02_final.ipynb
```

Responsável por:

* Ler as conversas.
* Classificar automaticamente os assuntos.
* Gerar resumos.
* Identificar categorias.

Arquivos gerados:

```text
analise_ia_atendimentos.xlsx
```

---

#### Etapa 3 - Investigação de Problemas

Notebook:

```text
notebooks/03_analise_erros.ipynb
```

Responsável por:

* Identificar chamados de correção.
* Identificar chamados de investigação.
* Detalhar problemas técnicos.
* Gerar ranking de erros.

Arquivos gerados:

```text
analise_cards_ia.xlsx
ranking_problemas.xlsx
```

---

### 7. Analisar os Resultados

Os resultados estarão disponíveis na pasta:

```text
data/processed/
```

Principais arquivos:

| Arquivo                      | Descrição                        |
| ---------------------------- | -------------------------------- |
| df_atendimentos.xlsx         | Atendimentos consolidados        |
| df_mensagens.xlsx            | Mensagens individuais            |
| analise_ia_atendimentos.xlsx | Classificação por IA             |
| analise_cards_ia.xlsx        | Problemas técnicos identificados |
| ranking_problemas.xlsx       | Ranking de problemas encontrados |

---

### 8. Power BI (Opcional)

Os arquivos gerados podem ser conectados diretamente ao Power BI para construção de dashboards.

Sugestões de indicadores:

* Categorias mais frequentes.
* Avaliações por categoria.
* Avaliações por empresa.
* Tempo médio de atendimento.
* Ranking de problemas.
* Performance dos operadores.
* Motivos de contato dos clientes.

---

## 🔄 Fluxo do Projeto

```text
Planilhas de Atendimento
            ↓
Tratamento dos Dados
            ↓
Consolidação das Conversas
            ↓
Classificação por IA
            ↓
Identificação de Problemas
            ↓
Geração de Indicadores
            ↓
Power BI / Dashboards
            ↓
Insights para o Negócio
```


## 🔍 Principais Análises

### Classificação Automática de Assuntos

A Inteligência Artificial analisa o conteúdo das conversas e identifica automaticamente o tema principal do atendimento.

Exemplos:

* Integração
* Sincronização
* Importação
* Ficha Técnica
* Ordem de Produção (OP)
* Saldo
* Cadastro
* Configuração
* Financeiro
* Treinamento
* Outros

---

### Identificação de Problemas Técnicos

Além da classificação geral, o projeto identifica atendimentos que demandaram:

* Correção de sistema
* Investigação técnica
* Análise de comportamento do sistema

Esses casos são separados dos atendimentos operacionais e de dúvidas simples.

---

### Detalhamento de Erros

Para atendimentos classificados como problemas técnicos, uma segunda análise é realizada para identificar o problema específico.

Exemplos:

* Produto não sincronizado
* Saldo incorreto
* Consumo de OP
* Erro de integração
* Cadastro inconsistente
* Ficha técnica não encontrada
* Problemas de importação

---

### Análise de Avaliações

O projeto permite relacionar:

* Categoria x Avaliação
* Empresa x Avaliação
* Problema x Avaliação

Facilitando a identificação dos fatores que impactam negativamente a experiência do cliente.

---

### Indicadores Operacionais

Também são gerados indicadores para acompanhamento da operação de suporte:

* Tempo médio de atendimento
* Quantidade de atendimentos por operador
* Quantidade de mensagens por atendimento
* Participação do cliente e operador na conversa
* Empresas com maior volume de chamados

---

## 📊 Resultados Obtidos

Com a estrutura desenvolvida é possível:

* Identificar os assuntos mais recorrentes.
* Priorizar correções com maior impacto.
* Mapear oportunidades de treinamento.
* Detectar falhas de integração.
* Melhorar processos internos.
* Acompanhar a evolução da qualidade do suporte.

---

## 📈 Visualização dos Dados

Os dados processados podem ser consumidos por ferramentas de Business Intelligence, como Power BI, permitindo a criação de dashboards executivos contendo:

* Ranking de categorias
* Ranking de problemas
* Avaliações por categoria
* Avaliações por empresa
* Tempo médio de atendimento
* Performance dos operadores
* Principais motivos de contato

---

## 🚀 Benefícios do Projeto

* Redução de análises manuais.
* Padronização da classificação dos atendimentos.
* Escalabilidade para grandes volumes de dados.
* Apoio à tomada de decisão baseada em dados.
* Visão estratégica sobre a operação de suporte.

---

## 💡 Possíveis Evoluções

* Dashboard em Power BI.
* Atualização automática dos dados.
* Integração com APIs de atendimento.
* Monitoramento em tempo real.
* Geração automática de relatórios executivos.
* Alertas para problemas recorrentes.

---

## 🏆 Resultado Final

O projeto transforma conversas de suporte em informações estruturadas, permitindo identificar padrões, problemas e oportunidades de melhoria de forma automática, utilizando Inteligência Artificial aplicada à análise de atendimentos.
