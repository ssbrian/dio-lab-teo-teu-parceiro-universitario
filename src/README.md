# Código da Aplicação

Esta pasta contém o código do **Téo**, agente financeiro educativo voltado para estudantes universitários clientes **Bradesco Universitário**. O código-fonte completo está no arquivo "app.py".

## Estrutura Atual

```text
src/
├── app.py              # Aplicação Streamlit, carregamento da base, prompt do Téo e chamada à Groq
└── requirements.txt    # Dependências do projeto
```

## Exemplo de `requirements.txt`

```text
streamlit
pandas
groq
```

## Como Rodar

Como `app.py` lê os arquivos usando caminhos relativos a `./data/` (`historico_atendimento.csv`, `transacoes.csv`, `perfil_investidor.json`, `produtos_financeiros.json` e `beneficios_universitarios.json`), execute o Streamlit a partir da **raiz do repositório**:

```bash
# Instalar dependências
pip install -r src/requirements.txt

# Rodar a aplicação a partir da raiz do projeto
streamlit run src/app.py
```

Ao abrir a interface no navegador, cole sua chave da API da **Groq** (`gsk_...`) no campo **Cole sua chave da API da Groq:** e envie sua dúvida no chat. Esse campo foi colocado na própria tela apenas para proteger a minha chave pessoal (sem expô-la no repositório) e facilitar para que qualquer outra pessoa teste o agente sem precisar modificar nada no código. A aplicação utiliza o modelo `openai/gpt-oss-120b` e mantém na tela apenas a última pergunta e a última resposta.

## Evidência de Execução

![Evidência de execução do Téo (Teste 1)](../assets/teste1.png)
