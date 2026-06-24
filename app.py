from flask import Flask, render_template, request, url_for, redirect
from models import db, Details
from flask_migrate import Migrate

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Muvi%406381@localhost/user_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/details/add', methods = ['GET', 'POST'])
def details_add():
    if request.method == 'POST':
        all_tab = Details(name = request.form['name'], age = request.form['age'], dob = request.form['dob'])
        db.session.add(all_tab)
        db.session.commit()

        return redirect(url_for('details_list'))

    return render_template('details_add.html')

@app.route('/details/list')
def details_list():
    date = Details.query.all()

    return render_template('details_list.html', name = date)

@app.route('/details/edit/<int:id>', methods = ['GET', 'POST'])
def details_edit(id):
    user = Details.query.get(id)


    if request.method == 'POST':
        user.name = request.form['name']
        user.age = request.form['age']
        user.dob = request.form['dob']
        db.session.commit()

        return redirect(url_for('details_list'))

    return render_template('details_edit.html', list = user)

@app.route('/details/delete/<int:id>')
def details_delete(id):
    data = Details.query.get(id)
    db.session.delete(data)
    db.session.commit()

    return redirect(url_for('details_list'))




if __name__ == '__main__':
    app.run(debug=True)