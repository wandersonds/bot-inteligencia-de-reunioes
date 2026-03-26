# 🎙️ Meeting AI - Inteligência de Reuniões com IA

Sistema completo de captura, transcrição e análise automática de reuniões utilizando IA.

## 🚀 Funcionalidades

- 🎙️ Captura de áudio do sistema (nível SO)
- 🧠 Detecção de fala automática
- 💾 Gravação estruturada de reuniões
- 📝 Transcrição com Whisper (local)
- 🤖 Sumarização com LLM (Ollama + Llama3)
- 🌐 Interface web com Streamlit
- 📄 Exportação do resumo em PDF

---

## 🧠 Arquitetura
# 🎙️ Meeting AI - Inteligência de Reuniões com IA

Sistema completo de captura, transcrição e análise automática de reuniões utilizando IA.

## 🚀 Funcionalidades

- 🎙️ Captura de áudio do sistema (nível SO)
- 🧠 Detecção de fala automática
- 💾 Gravação estruturada de reuniões
- 📝 Transcrição com Whisper (local)
- 🤖 Sumarização com LLM (Ollama + Llama3)
- 🌐 Interface web com Streamlit
- 📄 Exportação do resumo em PDF

---

## 🧠 Arquitetura
Áudio → Transcrição (Whisper) → IA (LLM) → Interface Web

## ⚙️ Tecnologias

- Python
- Whisper (Speech-to-Text)
- Ollama (LLM local)
- Streamlit (Frontend)
- ReportLab (PDF)
- FFmpeg

---

## 🛠️ Instalação
# 🚀 Instalação do FFmpeg no Windows

## 🟢 PASSO 1 — Baixar
Acesse o link:  
👉 https://www.gyan.dev/ffmpeg/builds/
Procure pela opção:
ffmpeg-release-essentials.zip
Clique para baixar.

---

## 🟢 PASSO 2 — Extrair
1. Vá até a pasta **Downloads**
2. Clique com o botão direito no arquivo `.zip`
3. Clique em **"Extrair tudo"**
👉 Será criada uma pasta parecida com:
ffmpeg-6.x-essentials_build

## 🟢 PASSO 3 — Organizar (IMPORTANTE)
1. Renomeie a pasta para:
ffmpeg
2. Mova a pasta para:
C:\ffmpeg

## 🟢 PASSO 4 — Verificar
Acesse o caminho:
C:\ffmpeg\bin
👉 Você **PRECISA** ver o arquivo:
ffmpeg.exe

## 🚀 PASSO 5 — Configurar PATH
Agora vamos informar ao Windows onde está o FFmpeg.
### 🔧 Como fazer:
1. Pressione `Win + S`
2. Digite: variáveis de ambiente
3. Clique em:👉 **Editar variáveis de ambiente do sistema**
4. Clique em:👉 **Variáveis de Ambiente**
5. Em **Variáveis do sistema**, encontre:👉 `Path`
6. Selecione → clique em **Editar**
7. Clique em **Novo**
8. Cole o caminho:C:\ffmpeg\bin
9. Clique em **OK** em todas as janelas
---
## ⚠️ PASSO 6 — Reiniciar Terminal
👉 **MUITO IMPORTANTE**
Feche o PowerShell (ou CMD) e abra novamente.
---
## 🧪 PASSO 7 — Testar
No terminal, execute:ffmpeg -version
---
## 🎯 Resultado esperado
Se tudo estiver correto, você verá algo como:ffmpeg version ...
--------------------------

## 🎯 instale o ollama:
https://ollama.com

## 🎯 rode no terminal antes de qualquer coisa
ollama run llama3

## 🎯 baixar dependencias do projeto
pip install -r requirements.txt


## 🎯 rodar o bot de gravação e resumo
python -m bot.meeting_bot

## 🎯 rodar a aplicação web
python -m bot.meeting_bot