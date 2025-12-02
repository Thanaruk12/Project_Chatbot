from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os

from tax_calculator import calculate_company_tax, calculate_personal_tax

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf', 'xlsx', 'xls'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# ตรวจสอบไฟล์ที่อนุญาต
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/company', methods=['GET', 'POST'])
def company():
    if request.method == 'POST':
        company_info = request.form.to_dict()
        file = request.files.get('statement')
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
            file.save(filepath)
            tax_result = calculate_company_tax(company_info, filepath)
            return render_template('result.html', result=tax_result, type="Company Tax")
    return render_template('company_form.html')

@app.route('/personal', methods=['GET', 'POST'])
def personal():
    if request.method == 'POST':
        personal_info = request.form.to_dict()
        tax_result = calculate_personal_tax(personal_info)
        return render_template('result.html', result=tax_result, type="Personal Tax")
    return render_template('personal_form.html')

if __name__ == '__main__':
    app.run(debug=True)
