from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>學號：41443105</h1><p>這是我的網際網路作業已成功上架！</p>"

if __name__ == '__main__':
    app.run(debug=True)
