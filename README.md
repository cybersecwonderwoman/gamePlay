# GamePlay Quiz - Interactive Quiz Platform

## 🚀 Funcionalidades Adicionadas

- ✅ **Temporizador configurável** (10-120 segundos por pergunta)
- ✅ **Embaralhar respostas** para cada jogador
- ✅ **Interface melhorada** com design moderno
- ✅ **Deploy no GitHub Pages** (versão estática)

## 📦 Instalação Local

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

## 🌐 Deploy no GitHub Pages

1. **Criar repositório no GitHub**
2. **Fazer upload dos arquivos**
3. **Ativar GitHub Pages** nas configurações
4. **Acessar**: `https://seu-usuario.github.io/nome-do-repo/static/`

### Passos detalhados:

```bash
# Inicializar git
git init
git add .
git commit -m "Initial commit"

# Conectar ao GitHub
git remote add origin https://github.com/SEU-USUARIO/kahoot-clone.git
git push -u origin main

# Ativar Pages: Settings > Pages > Source: Deploy from branch > main > /root
```

## 🎮 Como Usar

### Versão Online (GitHub Pages):
- **Host**: Acessa o link do GitHub Pages
- **Jogadores**: Usam o mesmo link e inserem o código

### Versão Local:
- **Host**: http://localhost:5000
- **Jogadores**: http://localhost:5000/join/CODIGO

## ⚙️ Configurações do Quiz

- **Tempo por pergunta**: 10-120 segundos
- **Embaralhar respostas**: Muda ordem para cada jogador
- **Múltiplas perguntas**: Quantas quiser
- **Ranking em tempo real**: Baseado em acerto + velocidade

## 🏆 Sistema de Pontuação

- **Resposta correta**: 100 pontos base
- **Bônus velocidade**: Menos tempo = mais pontos
- **Pontuação mínima**: 10 pontos
- **Resposta errada**: 0 pontos

## 📱 Compatibilidade

- ✅ Desktop
- ✅ Mobile
- ✅ Tablets
- ✅ Todos os navegadores modernos
