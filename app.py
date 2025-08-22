from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
db = SQLAlchemy(app)

class Donors(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    blood_type = db.Column(db.String(3), nullable=False)

    def __repr__(self):
        return '<Donor %r>' % self.name

@app.route('/', methods=['POST', 'GET'])
def index():
    if request.method == 'POST':
        id = request.form.get('id')
        name = request.form.get('name')
        blood_type = request.form.get('blood_type')
        new_donor = Donors(id=id, name=name, blood_type=blood_type)
        
        try:
            db.session.add(new_donor)
            db.session.commit()
            return redirect('/')
        except:
            return "There was an issue adding your donor."
    else:
        donors = Donors.query.order_by(Donors.id).all()
        return render_template('index.html', donors=donors)
    
@app.route('/delete/<int:id>')
def delete(id):
        donor_to_delete = Donors.query.get_or_404(id)
        try:
            db.session.delete(donor_to_delete)
            db.session.commit()
            return redirect('/')
        except:
            return "There was a problem deleting that donor."
        
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    if request.method == 'POST':
        donor = Donors.query.get_or_404(id)
        donor.name = request.form.get('name')
        donor.blood_type = request.form.get('blood_type')
        
        try:
            db.session.commit()
            return redirect('/')
        except:
            return "There was an issue updating your donor."
        
    else:
        donor = Donors.query.get_or_404(id)
        return render_template('update.html', donor=donor)

if __name__ == '__main__':
    app.run(debug=True)