from flask import Flask, render_template

app = Flask(__name__)

# Single route — everything runs client-side via localStorage
@app.route('/')
def home():
    return render_template('index.html')

# Catch-all: any short code route just loads the same page.
# The JS handles link clicks directly without needing the server.
@app.route('/<path:code>')
def catch_all(code):
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)