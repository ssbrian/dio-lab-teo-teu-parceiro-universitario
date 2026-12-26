# 🤖 Téo — Agente Financeiro Educativo 🎓

Protótipo desenvolvido para o desafio da DIO. O **Téo** apoia clientes do **Bradesco Universitário** na organização do orçamento, na construção da primeira reserva de emergência e no uso de benefícios ligados à vida acadêmica, sem fazer recomendação direta de investimento.

## 🎥 Pitch em Vídeo (3 minutos)

Assista à apresentação completa do projeto: [Link do vídeo]

> O roteiro falado e o checklist da gravação estão em `docs/05-pitch.md`.

## 💡 O Que o Téo Faz

- **Consulta contextualizada:** cruza registros fornecidos pelo cliente com os catálogos do banco antes de responder. Para esta demonstração, `./data/` reúne os dados do cliente fictício Lucas (`transacoes.csv`, `historico_atendimento.csv` e `perfil_investidor.json`) e os catálogos de produtos e benefícios (`produtos_financeiros.json` e `beneficios_universitarios.json`).
- **Educação financeira sem indicação direta:** explica conceitos como reserva de emergência e renda fixa respeitando o perfil conservador, sem dizer onde aplicar o dinheiro.
- **Proatividade com benefícios:** relaciona despesas reais do mês (alimentação, cinema, cursos e transporte) a vantagens universitárias e oportunidades via CIEE.
- **Limites contra alucinação:** recusa perguntas fora do tema financeiro e admite quando um produto não existe na base.

## 📁 Documentação e Pastas

- `docs/` — reúne os 5 documentos do projeto (do escopo e arquitetura até avaliação e roteiro do pitch).
- `data/` — concentra os 5 arquivos simulados usados no contexto da conversa (em CSV e JSON).
- `src/` — guarda `app.py`, `requirements.txt` e o guia local de execução.
- `assets/` — armazena os prints dos 5 cenários validados (`teste1.png` até `teste5.png`).
- `examples/` — mantém os materiais de referência do desafio original.

## ▶️ Como Executar Localmente

Execute os comandos a partir da **raiz do repositório**, pois a aplicação lê `./data/` por caminho relativo:

```bash
pip install -r src/requirements.txt
streamlit run src/app.py
```

Com a interface aberta no navegador, cole sua chave da API da **Groq** (`gsk_...`) no campo **Cole sua chave da API da Groq:** e envie sua pergunta. Esse campo fica na própria tela para proteger a chave pessoal e permitir testes sem editar o código. A aplicação usa o modelo `openai/gpt-oss-120b` e exibe apenas a última interação.

## ✅ Avaliação

Todos os 5 cenários registrados em `docs/04-metricas.md` foram validados como corretos: soma de gastos com alimentação (`R$ 328,00`), explicação educativa para perfil conservador, recusa fora de escopo, tratamento de produto inexistente e sugestão proativa de benefícios universitários.

Ao final do projeto, adicionei um plano de fundo gerado por IA para dar mais personalidade e identidade visual ao Téo, reunindo o personagem e a logo do Bradesco.

![Evidência de execução do Téo (Teste 1)](assets/readme.png)
