from flask import Flask, redirect, url_for, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/success/<name>')
def success(name):
    method_used = request.args.get('method', 'POST')
    return render_template('index.html', name=name, method=method_used)

@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        user = request.form['nm']
        return redirect(url_for('success', name=user, method='POST'))
    else:
        user = request.args.get('nm')
        return redirect(url_for('success', name=user, method='GET'))

if __name__ == '__main__':
    app.run(debug=True)