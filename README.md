# Tradutor de Artigos (Microsoft Translator)

Este utilitário traduz arquivos de texto/artigos usando o serviço Microsoft Translator (Azure Cognitive Services).

Pré-requisitos

- Python 3.8+
- Instalar dependências: `pip install -r requirements.txt`
- Configurar variáveis de ambiente:
  - `TRANSLATOR_KEY` — chave da subscription
  - `TRANSLATOR_ENDPOINT` — endpoint do serviço (ex: `https://api.cognitive.microsofttranslator.com`)
  - `TRANSLATOR_REGION` — (opcional) região do recurso

Exemplo de uso

```
export TRANSLATOR_KEY=... 
export TRANSLATOR_ENDPOINT=https://api.cognitive.microsofttranslator.com
python tradutor.py --input artigo.txt --output artigo_pt.txt --to pt
```

Ou usar stdin/stdout:

```
cat artigo.txt | python tradutor.py --to pt > artigo_pt.txt
```

Observações

- O script divide o texto em blocos para evitar limites de tamanho da API.
- Preserve cópias de segurança dos seus artigos antes de processar.
