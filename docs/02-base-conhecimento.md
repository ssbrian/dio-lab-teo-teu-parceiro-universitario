# Base de Conhecimento

## Dados Utilizados

Foram utilizados os arquivos mockados da pasta `data`, adaptados para a rotina de um estudante universitário em 2026, além de um quinto arquivo dedicado aos benefícios da conta **Bradesco Universitário**:

| Arquivo | Formato | Utilização no Agente |
|---------|---------|---------------------|
| `historico_atendimento.csv` | CSV | Contextualizar interações anteriores em canais digitais (`chat` e `app`) |
| `perfil_investidor.json` | JSON | Adaptar explicações educativas ao perfil conservador, à renda e às metas com prazo |
| `produtos_financeiros.json` | JSON | Servir como referência educativa sobre produtos de baixo risco, sem recomendação explícita |
| `beneficios_universitarios.json` | JSON | Permitir sugestões proativas de vantagens do **Bradesco Universitário** conforme os gastos |
| `transacoes.csv` | CSV | Analisar entradas, saídas e padrões de consumo da vida universitária |

---

## Adaptações nos Dados

Os dados mockados originais foram atualizados para **setembro e outubro de 2026** e reescritos para refletir a realidade de um universitário:

- **`transacoes.csv`:** Substituiu gastos de adulto assalariado por receitas de bolsa estágio (`R$ 1.600,00`), ajuda de custo dos pais (`R$ 1.500,00`) e monitoria de cálculo (`R$ 300,00`), totalizando `R$ 3.400,00` de entrada contra `R$ 1.517,80` de saída (saldo positivo de `R$ 1.882,20`), com gastos como república estudantil, transporte universitário, curso de Python, curso de inglês e cinema.
- **`historico_atendimento.csv`:** Trocou dúvidas sobre `CDB` e `Tesouro Selic` por atendimentos sobre liquidez da reserva de emergência (sem indicação de ativo), envio de comprovante de matrícula, cursos online, cinema e parceria com o **CIEE**.
- **`perfil_investidor.json`:** Passou a representar **Lucas Mendes** (`20` anos, estudante de Engenharia e estagiário, perfil `conservador`, `aceita_risco: false`), com metas para completar a reserva de emergência de 3 meses (`R$ 4.600,00` até `2027-06`) e fazer intercâmbio (`R$ 12.000,00` até `2028-07`).
- **`produtos_financeiros.json`:** Manteve apenas opções de renda fixa de baixo risco (`Poupança`, `CDB Liquidez Diária`, `Tesouro Selic` e `Tesouro IPCA+`) marcadas explicitamente para **uso educativo**.
- **`beneficios_universitarios.json`:** Arquivo adicionado com o mesmo esquema de 6 chaves (`nome`, `categoria`, `risco`, `rentabilidade`, `aporte_minimo`, `indicado_para`) para separar o que o Téo pode sugerir proativamente (conta universitária, cursos online, cinema e parceria com o CIEE) do catálogo educativo de produtos financeiros.

---

## Estratégia de Integração

### Como os dados são carregados?
Há duas possibilidades para disponibilizar a base de conhecimento ao **Téo**:

1. **Injeção direta no prompt:** Colar manualmente o conteúdo resumido dos arquivos `CSV` e `JSON` diretamente no contexto inicial da conversa (prático para testes rápidos em interfaces de chat).
2. **Carregamento via código Python:** Ler os arquivos da pasta `data` no início da sessão usando `pandas` e `json` para montar o contexto enviado ao modelo:

```python
import json
import pandas as pd

# CSVs
historico = pd.read_csv("data/historico_atendimento.csv")
transacoes = pd.read_csv("data/transacoes.csv")

# JSONs
with open("data/perfil_investidor.json", "r", encoding="utf-8") as f:
    perfil = json.load(f)

with open("data/produtos_financeiros.json", "r", encoding="utf-8") as f:
    produtos = json.load(f)

with open("data/beneficios_universitarios.json", "r", encoding="utf-8") as f:
    beneficios = json.load(f)
```

### Como os dados são usados no prompt?
O `system prompt` define a persona do **Téo** e a regra de uso das bases: `transacoes.csv`, `historico_atendimento.csv`, `perfil_investidor.json` e `produtos_financeiros.json` entram no contexto do cliente (sendo `produtos_financeiros.json` usado apenas para explicações conceituais e educativas, sem recomendação explícita de investimento), enquanto `beneficios_universitarios.json` alimenta sugestões proativas ligadas aos gastos e à rotina acadêmica.

---

## Exemplo de Contexto Montado

```text
Dados do Cliente:
- Nome: Lucas Mendes (20 anos, Estudante de Engenharia e Estagiário)
- Perfil: Conservador (aceita_risco: false)
- Renda mensal (out/2026): R\$ 3.400,00
- Saídas (out/2026): R\$ 1.517,80 | Saldo do mês: R\$ 1.882,20
- Reserva atual: R\$ 1.200,00 | Meta: R\$ 4.600,00 até 2027-06

Últimas transações relevantes:
- 07/10: Curso online de Python - R\$ 89,90 (estudos)
- 10/10: Cinema e pipoca - R\$ 54,00 (lazer)
- 20/10: Mensalidade curso de inglês - R\$ 185,00 (estudos)

Histórico recente:
- 08/10 (chat): Dúvida sobre como reduzir gastos com capacitação após curso de Python
- 21/10 (chat): Orientação sobre bolsa de estágio e parceria com o CIEE

Benefícios elegíveis para sugestão proativa:
- Cursos Online Bradesco Universitário | Acesso Facilitado a Cinema | Parceria Bradesco e CIEE
