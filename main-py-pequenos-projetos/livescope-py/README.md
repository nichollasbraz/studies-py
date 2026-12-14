# livescope ai — protótipo

Protótipo acadêmico/conceitual de inteligência operacional para eventos esportivos ao vivo.

## O que funciona nesta versão
- leitura de uma base CSV sintética;
- cálculo de indicadores e apresentação de gráficos;
- identificação do pico de erros;
- preparação de um prompt com métricas calculadas para interpretação por IA.

## O que não está integrado
- conexão com plataformas de streaming ou infraestrutura real;
- ingestão automática em tempo real;
- chamada automática a uma API de IA;
- recomendações operacionais executáveis.

## Como executar
1. Instale Python 3.10 ou superior.
2. Abra o terminal nesta pasta.
3. Execute:

```bash
python -m venv .venv
```

No Windows:
```bash
.venv\Scripts\activate
```

4. Instale as dependências:
```bash
pip install -r requirements.txt
```

5. Inicie:
```bash
streamlit run app.py
```

Os dados em `data/event_metrics.csv` são inteiramente fictícios e foram criados apenas para demonstrar o fluxo.
