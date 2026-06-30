# Azure Cognitive Services - Suite Completa

Suite de projetos utilizando **Azure Cognitive Services** da Microsoft para diferentes tarefas de IA e processamento de dados.

## 🎯 Serviços Integrados

Este repositório integra os seguintes serviços do Azure:

1. **Face API** - Detecção e análise de rostos em imagens
2. **Computer Vision** - Análise avançada de imagens e detecção de objetos
3. **Speech Services** - Conversão de fala para texto e texto para fala
4. **Azure Cognitive Search** - Busca e indexação inteligente de dados
5. **Azure Key Vault** - Gerenciamento seguro de credenciais

## 📋 Estrutura do Projeto

```
Azure-Cognitive-Services/
├── facial-detection/          # Face API - Detecção de rostos
│   ├── detect_faces.py
│   └── .env
├── computer-vision/           # Computer Vision API - Análise de imagens
│   ├── object_detection.py
│   └── .env
├── cognitive-speech/          # Speech Services - Processamento de áudio
│   ├── speech_to_text.py
│   ├── text_to_speech.py
│   ├── translate.py
│   ├── get_secret.py
│   ├── audio/
│   └── .env
├── cognitive-search/          # Azure Cognitive Search
│   ├── search.py
│   └── .env
└── requirements.txt
```

## 🔧 Requisitos

- Python 3.8+
- Conta Microsoft Azure com os seguintes serviços:
  - Face API
  - Computer Vision
  - Speech Services
  - Cognitive Search
  - Key Vault (opcional, para gerenciamento seguro de credenciais)
- Variáveis de ambiente configuradas

## 📦 Instalação

### 1. Clone ou configure o projeto
```bash
cd Azure-Cognitive-Services
```

### 2. Crie um ambiente virtual
```bash
python -m venv .venv
```

### 3. Ative o ambiente virtual

**Windows (PowerShell):**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
.\.venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source .venv/bin/activate
```

### 4. Instale as dependências
```bash
pip install -r requirements.txt
```

## 🔐 Configuração da Azure

### Arquivo `.env`

Crie um arquivo `.env` na raiz do projeto com as suas credenciais:

```env
# Face API
azure_key=SEU_FACE_API_KEY
azure_endpoint=https://SEU_REGION.api.cognitive.microsoft.com/
azure_region=SEU_REGION

# Cognitive Search
search_service_name=SEU_SEARCH_SERVICE_NAME
search_api_key=SEU_SEARCH_API_KEY
search_index_name=SEU_SEARCH_INDEX_NAME
```

---

## 🚀 Serviços em Detalhes

### 1. 👤 Face API - Detecção de Rostos

**Localização:** `facial-detection/detect_faces.py`

**Funcionalidades:**
- Detecção de rostos em imagens
- Extração de atributos faciais (óculos, oclusão, acessórios, desfoque, exposição, ruído)
- Desenho de retângulos marcando os rostos
- Suporte a imagens via URL

**Como usar:**
```bash
python facial-detection/detect_faces.py
```

**Saída:**
- Console: JSON com dados dos rostos detectados
- Arquivo: `detected_faces.jpg` com retângulos marcando os rostos

**Exemplo de resposta:**
```json
[
  {
    "faceId": "abc123...",
    "faceRectangle": {
      "top": 100,
      "left": 150,
      "width": 200,
      "height": 250
    },
    "faceAttributes": {
      "glasses": "NoGlasses",
      "occlusion": {...},
      "blur": {...}
    }
  }
]
```

**Documentação:**
- [Azure Face API](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-identity)
- [Modelos de Detecção](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/concepts/face-detection-model-selection)

---

### 2. 🖼️ Computer Vision - Análise de Imagens

**Localização:** `computer-vision/object_detection.py`

**Funcionalidades:**
- Detecção de objetos em imagens
- Leitura de texto (OCR)
- Análise de tags e categorias
- Detecção de pessoas
- Geração de crops inteligentes
- Suporte a múltiplos idiomas

**Como usar:**
```bash
python computer-vision/object_detection.py
```

**Recursos disponíveis:**
- `VisualFeatures.TAGS` - Tags das imagens
- `VisualFeatures.OBJECTS` - Detecção de objetos
- `VisualFeatures.READ` - OCR (leitura de texto)
- `VisualFeatures.PEOPLE` - Detecção de pessoas
- `VisualFeatures.SMART_CROPS` - Crops inteligentes

**Documentação:**
- [Azure Computer Vision](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview)
- [Image Analysis API](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/concept-tagging-images)

---

### 3. 🎤 Speech Services - Processamento de Áudio

**Localização:** `cognitive-speech/`

#### 3.1 Speech-to-Text (Fala para Texto)
**Arquivo:** `speech_to_text.py`

```bash
python cognitive-speech/speech_to_text.py
```

**Funcionalidades:**
- Reconhecimento de fala em tempo real
- Suporte a múltiplos idiomas (configurado para pt-BR)
- Processamento de arquivos de áudio
- Retorno de texto transcrito

**Configuração:**
```python
speech_config.speech_recognition_language = "pt-BR"
```

#### 3.2 Text-to-Speech (Texto para Fala)
**Arquivo:** `text_to_speech.py`

```bash
python cognitive-speech/text_to_speech.py
```

**Funcionalidades:**
- Síntese de fala natural
- Múltiplas vozes disponíveis
- Suporte a múltiplos idiomas
- Saída em arquivo de áudio WAV

**Configuração:**
```python
speech_config.speech_synthesis_voice_name = "pt-BR-LeilaNeural"
```

#### 3.3 Tradução de Texto
**Arquivo:** `translate.py`

```bash
python cognitive-speech/translate.py
```

**Funcionalidades:**
- Tradução entre idiomas
- Integração com Speech Services

#### 3.4 Gerenciamento Seguro de Credenciais
**Arquivo:** `get_secret.py`

Utiliza **Azure Key Vault** para armazenar e recuperar credenciais de forma segura.

**Documentação:**
- [Azure Speech Services](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/)
- [Speech-to-Text](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-to-text)
- [Text-to-Speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech)

---

### 4. 🔍 Azure Cognitive Search - Busca Inteligente

**Localização:** `cognitive-search/search.py`

**Funcionalidades:**
- Criação de índices de busca
- Upload de documentos
- Busca com queries
- Filtros avançados (OData)
- Busca full-text
- Indexação de dados estruturados

**Como usar:**

```bash
python cognitive-search/search.py
```

**Operações disponíveis:**

1. **Criar índice:**
```python
create_search_index()
```

2. **Upload de documentos:**
```python
upload_documents()
```

3. **Busca simples:**
```python
search_documents_with_query("Product 1")
```

4. **Busca com filtros:**
```python
search_documents_with_filter("*", "metadata/price gt 20")
```

**Sintaxe de Filtros OData:**
- Comparadores: `eq`, `ne`, `gt`, `lt`, `ge`, `le`
- Operadores: `and`, `or`, `not`
- Strings: Use aspas simples `'valor'`
- Campos complexos: `metadata/price`

**Exemplo de filtro:**
```python
"metadata/category eq 'Electronics' and metadata/price lt 50"
```

**Documentação:**
- [Azure Cognitive Search](https://learn.microsoft.com/en-us/azure/search/)
- [OData Filter Syntax](https://learn.microsoft.com/en-us/azure/search/search-query-odata-syntax-reference)
- [Python SDK](https://learn.microsoft.com/en-us/python/api/overview/azure/search-documents-readme)

---

### 5. 🔐 Azure Key Vault - Gerenciamento de Segredos

**Integrado em:** `cognitive-speech/get_secret.py`

**Funcionalidades:**
- Armazenamento seguro de credenciais
- Acesso controlado a segredos
- Auditoria de acesso
- Rotação de chaves

**Como usar com Key Vault:**

```python
from get_secret import VariablesManagement

secrets = VariablesManagement()
api_key = secrets.KEY
region = secrets.REGION
```

**Documentação:**
- [Azure Key Vault](https://learn.microsoft.com/en-us/azure/key-vault/)
- [Python SDK](https://learn.microsoft.com/en-us/python/api/overview/azure/keyvault-secrets-readme)

---

## ⚠️ Troubleshooting

### Erro: "Feature is not supported, missing approval for Identification,Verification"

**Causa:** Sua conta Azure não tem acesso às funcionalidades de identificação/verificação.

**Solução:**
- Solicite acesso em: [aka.ms/facerecognition](https://aka.ms/facerecognition)
- Use apenas detecção básica (sem `returnFaceId`)

### Erro: "OSError: cannot write mode P as JPEG"

**Causa:** A imagem está em modo paleta.

**Solução:** O código já converte automaticamente para RGB antes de salvar.

### Erro: "credentials not set in .env"

**Verificar:**
- Se o arquivo `.env` existe na raiz do projeto
- Se as variáveis estão preenchidas corretamente
- Se não há espaços em branco extras

### Erro: "Invalid expression: Syntax error" no Cognitive Search

**Causa:** Sintaxe incorreta no filtro OData.

**Soluções:**
- Use aspas simples para strings: `'valor'` em vez de `"valor"`
- Não inclua `$filter=` no filtro, apenas a expressão
- Certifique-se que o campo é filtrável (add `filterable=True` no schema)

### Erro: "ResourceNotFound" ao deletar índice

**Causa:** O índice não existe.

**Solução:** Tente criar um novo índice.

---

## 📚 Referências Gerais

- [Azure AI Services](https://learn.microsoft.com/en-us/azure/ai-services/)
- [Azure SDK for Python](https://learn.microsoft.com/en-us/python/api/overview/azure/)
- [Python Requests Library](https://docs.python-requests.org/)
- [Pillow (PIL)](https://pillow.readthedocs.io/)

---

## 💡 Dicas

- **Teste com diferentes URLs**: Experimente com diferentes imagens para testar a robustez
- **Customize atributos**: Modifique `returnFaceAttributes` para extrair diferentes atributos
- **Use os modelos corretos**: `detection_03` para melhor performance
- **Filtros complexos**: Combine múltiplos filtros com `and`/`or` no Cognitive Search
- **Armazene credenciais**: Use Key Vault em produção em vez de `.env`

---

## 📝 Dependências

```
azure-ai-vision-imageanalysis==1.0.0
azure-cognitiveservices-speech==1.50.0
azure-search-documents==12.0.0
azure-core==1.41.0
azure-identity==1.25.3
azure-keyvault-secrets==4.11.0
python-dotenv==1.2.2
requests==2.34.2
Pillow==12.2.0
```

---

## 🔒 Segurança

⚠️ **Nunca commit** seu arquivo `.env` no repositório!

**Adicione ao `.gitignore`:**
```
.env
.venv/
*.jpg
*.wav
__pycache__/
.pytest_cache/
*.pyc
```

**Boas práticas:**
- Use Azure Key Vault em produção
- Nunca compartilhe chaves de API
- Rotacione as chaves regularmente
- Use identidades gerenciadas quando possível

---

## 👤 Autor

Projeto desenvolvido para aprender Azure Cognitive Services na Pós-Tech.

## 📄 Licença

MIT License
