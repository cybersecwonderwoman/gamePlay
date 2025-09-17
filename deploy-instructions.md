# 🚀 Como Fazer Deploy no GitHub Pages

## Opção 1: Deploy Estático (Recomendado)

1. **Criar repositório no GitHub**
   - Vá em github.com e crie um novo repositório
   - Nome sugerido: `kahoot-clone`

2. **Upload dos arquivos**
   ```bash
   cd kahoot_app
   git init
   git add .
   git commit -m "Quiz app inicial"
   git remote add origin https://github.com/SEU-USUARIO/kahoot-clone.git
   git push -u origin main
   ```

3. **Ativar GitHub Pages**
   - Vá em Settings > Pages
   - Source: Deploy from a branch
   - Branch: main
   - Folder: / (root)

4. **Acessar a aplicação**
   - URL: `https://SEU-USUARIO.github.io/kahoot-clone/static/`

## Opção 2: Deploy com Servidor (Heroku/Railway)

Para a versão completa com WebSockets, use:

### Heroku:
```bash
# Instalar Heroku CLI
# Criar Procfile
echo "web: gunicorn app:app" > Procfile

# Deploy
heroku create seu-app-name
git push heroku main
```

### Railway:
1. Conecte seu GitHub ao Railway
2. Selecione o repositório
3. Deploy automático

## 📝 Arquivos Necessários

- `static/index.html` - Versão standalone para GitHub Pages
- `app.py` - Servidor Flask (para deploy com servidor)
- `requirements.txt` - Dependências Python
- `Procfile` - Para Heroku

## 🔧 Configurações

A versão estática usa localStorage para simular o servidor, permitindo:
- ✅ Criar quizzes
- ✅ Múltiplos jogadores (mesmo dispositivo)
- ✅ Temporizador e embaralhamento
- ✅ Sistema de pontuação

Para jogadores em dispositivos diferentes, use a versão com servidor.
