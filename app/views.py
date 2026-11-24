from app import app

@app.route('/')
def home():
    return "Nattakit says 'Hello world!'"
