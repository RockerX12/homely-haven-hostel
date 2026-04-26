from flask import Flask, render_template

app = Flask(__name__)

@app.route('/\')
def home():
    return render_template('index.html')

@app.route('/rooms')
def rooms():
    return render_template('rooms.html')

@app.route('/facilities')
def facilities():
    return render_template('facilities.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)