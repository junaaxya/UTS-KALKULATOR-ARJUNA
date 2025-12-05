from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculator():
    current_value = ''

    if request.method == 'POST':
        current_value = request.form.get('current_value', '')
        
       
        pressed_button = request.form.get('button')

        
        if pressed_button == 'AC':
            current_value = ''
            
        elif pressed_button == '=':
            
            try:
                current_value = str(eval(current_value))
            except Exception:
                current_value = 'Error'
                
        else:
            current_value += pressed_button

    return render_template('index.html', display=current_value)

if __name__ == '__main__':
    app.run(debug=True)