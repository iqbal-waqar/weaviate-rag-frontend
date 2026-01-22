# Pakistan Law RAG Frontend

Beautiful Streamlit frontend for the Pakistan Law RAG system.

## 🚀 Features

- Modern chat interface with smooth animations
- Real-time communication with FastAPI backend
- Message history
- Responsive design
- Beautiful gradient UI

## 🛠️ Local Development

### 1. Install Dependencies

```bash
cd frontend
pip install -r requirements.txt
```

### 2. Run the App

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## 🌐 Streamlit Cloud Deployment

### Step 1: Push to GitHub

```bash
git add .
git commit -m "Update frontend with Railway backend URL"
git push origin main
```

### Step 2: Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click **"New app"**
3. Select your GitHub repository
4. Set:
   - **Main file path**: `frontend/app.py`
   - **Python version**: 3.10 or higher
5. Click **"Deploy"**

### Step 3: (Optional) Add Secrets

If you want to use a different backend URL, add this to Streamlit Cloud secrets:

```toml
BACKEND_URL = "https://your-custom-backend-url.com"
```

## 📡 Backend Connection

The frontend connects to:
```
https://weaviate-rag-backend-production.up.railway.app
```

## 🎨 Customization

Edit `app.py` to customize:
- Colors and gradients
- Chat message styles
- Header text
- Sidebar content

## 📝 License

MIT License
