from flask import Flask, render_template, request, redirect, url_for, send_from_directory
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
# إعداد المسارات وقاعدة البيانات
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///documents.db'
app.config['UPLOAD_FOLDER'] = os.path.join(os.getcwd(), 'uploads')
app.config['SECRET_KEY'] = 'mysecretkey'

# إنشاء مجلد الرفع تلقائياً
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

db = SQLAlchemy(app)

# جدول المستندات
class Document(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)

@app.route('/')
def index():
    docs = Document.query.all()
    return render_template('index.html', docs=docs)

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files.get('file')
    category = request.form.get('category')
    if file and file.filename:
        # حفظ الملف في مجلد uploads
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], file.filename))
        # حفظ البيانات في قاعدة البيانات
        new_doc = Document(filename=file.filename, category=category)
        db.session.add(new_doc)
        db.session.commit()
    return redirect(url_for('index'))

# الدالة الجديدة لفتح الملفات وعرضها
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)