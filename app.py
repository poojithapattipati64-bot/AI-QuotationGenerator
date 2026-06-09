from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():

    product = request.form['product']
    quantity = int(request.form['quantity'])
    institution = request.form['institution']

    price = 2000

    total = quantity * price

    quotation = f"""
Dear Sir/Madam,

Thank you for your enquiry.

We are pleased to provide a quotation for {quantity} {product}(s) for your {institution}.

Total Amount: ₹{total}

Regards,
ABC Technologies
"""

    return render_template(
        'result.html',
        quotation=quotation
    )

if __name__ == '__main__':
    app.run(debug=True)