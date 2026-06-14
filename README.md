# Azure Cognitive Services - Detecção de Rostos

Projeto de detecção de rostos em imagens utilizando **Azure Face API**, um serviço de Inteligência Artificial da Microsoft para reconhecimento facial.

## 📋 Sobre o Projeto

Este projeto utiliza a **Azure Cognitive Services - Face API** para:
- Detectar rostos em imagens
- Extrair atributos faciais (óculos, oclusão, acessórios, desfoque, exposição, ruído)
- Desenhar retângulos em torno dos rostos detectados
- Salvar a imagem processada

## 🔧 Requisitos

- Python 3.8+
- Conta Microsoft Azure com acesso ao serviço Face API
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

### Passo 1: Crie um arquivo `.env`

Na raiz do projeto, crie um arquivo chamado `.env` com as suas credenciais:

```env
azure_key=SEU_AZURE_KEY_AQUI
azure_endpoint=https://SEU_REGION.api.cognitive.microsoft.com/
azure_region=SEU_REGION
```

### Passo 2: Obtenha as credenciais da Azure

1. Acesse o [Portal Azure](https://portal.azure.com)
2. Crie um recurso **Face API** (Cognitive Services)
3. Copie a chave de acesso e o endpoint
4. Anote a região (ex: eastus, westeurope, etc.)

## 🚀 Como Usar

Execute o script principal:

```bash
python detect_faces.py
```

### O que o script faz:

1. Conecta-se à Azure Face API
2. Faz upload de uma imagem (via URL)
3. Detecta todos os rostos na imagem
4. Extrai atributos faciais
5. Desenha retângulos vermelhos ao redor dos rostos
6. Exibe a imagem processada
7. Salva o resultado como `detected_faces.jpg`

## 🎨 Saída

- **Console**: JSON com dados dos rostos detectados (coordenadas, atributos, etc.)
- **Imagem**: `detected_faces.jpg` com retângulos marcando os rostos

### Exemplo de saída JSON:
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
      "blur": {...},
      ...
    }
  }
]
```

## ⚠️ Troubleshooting

### Erro: "Feature is not supported, missing approval for Identification,Verification"

Este erro ocorre quando sua conta Azure não tem acesso às funcionalidades de identificação/verificação.

**Solução:**
- Solicite acesso em: [aka.ms/facerecognition](https://aka.ms/facerecognition)
- Enquanto isso, use apenas detecção básica (sem `returnFaceId`)

### Erro: "OSError: cannot write mode P as JPEG"

A imagem baixada está em modo paleta. O script já converte automaticamente para RGB antes de salvar.

### Erro: "credentials not set in .env"

Verifique:
- Se o arquivo `.env` existe na raiz do projeto
- Se as variáveis estão preenchidas corretamente
- Se não há espaços em branco extras

## 📚 Referências

- [Azure Face API Documentation](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-identity)
- [Modelos de Detecção](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/concepts/face-detection-model-selection)
- [Python Requests Library](https://docs.python-requests.org/)
- [Pillow (PIL)](https://pillow.readthedocs.io/)

## 💡 Dicas

- **Teste com diferentes URLs**: Experimente com diferentes imagens para testar a robustez
- **Atributos disponíveis**: Customize os atributos faciais solicitados no parâmetro `returnFaceAttributes`
- **Modelos**: Use `detection_03` para melhor performance e `recognition_04` para reconhecimento

## 📝 Dependências

- `requests`: Para requisições HTTP
- `Pillow`: Para manipulação de imagens
- `python-dotenv`: Para carregar variáveis de ambiente

## 🔒 Segurança

⚠️ **Nunca commit** seu arquivo `.env` no repositório!

Adicione ao `.gitignore`:
```
.env
.venv/
*.jpg
__pycache__/
```

## 👤 Autor

Projeto desenvolvido para aprender Azure Cognitive Services.

## 📄 Licença

MIT License
