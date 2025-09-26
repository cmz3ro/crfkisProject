from flask import Flask,render_template,url_for,redirect,request,flash,jsonify
from dataBaseFunction import init_db,db_query,get_users
import calendar


app = Flask(__name__)
app.config['SECRET_KEY'] = "sadasdasdqwerqwerqwerqwerqwewqerwer12312312"
menu = {"/":"Главная",
        "/persons":"Пользователи",
        "##":"Список секций",
        "#":"Расписание занятий",
        "/registerPerson":"Добавить пользователя",
        "/cardPerson": "Карточка пользователя"}


#Добавляем запить в БД
@app.route('/usercreatepost', methods=['POST'])
def usercreatepost():
    if request.method == 'POST':
        name = request.form['name']
        lastname = request.form['lastname']
        surname = request.form['surname']
        email = request.form['email']
        phone = request.form['phone']
        room = request.form['room']
        address = request.form['address']
        # listAddUser = [name,lastname,surname,email,phone,room]
        dictAddUser = {
            "name":name,
            "lastname":lastname,
            "surname": surname,
            "phone": phone,
            "email": email,
            "address": address,
            "room":room
        }
        print(dictAddUser)
        db_query("INSERT INTO users (name,lastname, surname, phone, email, address, room ) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (dictAddUser['name'], dictAddUser['lastname'],
             dictAddUser['surname'], dictAddUser['phone'],
             dictAddUser['email'], dictAddUser['address'],
             dictAddUser['room'],
             )
        )
        flash('Сообщение отправлено')
        return redirect(url_for('registerPerson'))
    return "Ошибка страницы"

week = [[0, 0, 1, 2, 3, 4, 5], [6, 7, 8, 9, 10, 11, 12], [13, 14, 15, 16, 17, 18, 19], [20, 21, 22, 23, 24, 25, 26], [27, 28, 29, 30, 31, 0, 0]]


@app.route("/createdatabase")
def createDataBase():
    init_db()
    return redirect(url_for("index"))

@app.route("/")
def index():
    activ_menu = url_for('index')
    return render_template("index.html",menu=menu,title="General page",activ_menu=activ_menu)

@app.route("/about")
def about():
    return render_template("about.html",menu=menu,title="About page")

@app.route("/registerPerson")
def registerPerson():
    activ_menu = url_for('registerPerson')
    return render_template("registerPerson.html",menu=menu,title="RegisterPerson",activ_menu=activ_menu)


@app.route("/cardPerson1", methods=['POST'])
def cardPerson1():
    calcList = []
    mouthnamelist =[]
    mouthandweek = []
    if request.method == 'POST':
        # pass
        year = request.form['year']
        month = request.form['month']
        if int(month) == 13 :
            for countMouth in range(1,13):
                cal = calendar.monthcalendar(int(year), countMouth)
                # print(countMouth)
                calcList.append(cal)
                # print(calcList)
            # month = int(month)-1
                mouthnamelist.append(calendar.month_name[countMouth])
            # mouthandweek.append(mouthnamelist)
            # mouthandweek.append(calcList)
            # for week in calcList:
            #     for mouth in mouthnamelist:
            #         week.append(mouth)
            #         print(week)
            #         continue
            #     continue
            for x in range(0,12):
                # print(calcList[x])
                calcList[x].insert(0,mouthnamelist[x])
            print(calcList)
            activ_menu = url_for('cardPerson')
            return render_template("cardPerson.html", title="Card person", menu=menu, activ_menu=activ_menu,callist=calcList)

        # print(year)
        # print(month)
        cal = calendar.monthcalendar(int(year), int(month))
        # print(cal)
        activ_menu = url_for('cardPerson')
    return render_template("cardPerson.html", weeks=cal , title="Card person", menu=menu, activ_menu=activ_menu)

@app.route("/cardPerson" )
def cardPerson():
        # if request.method == 'POST':
        #     year = request.form['year']
        #     month = request.form['month']
        #     cal = calendar.monthcalendar(year, month)
        #     print(cal)
        #     activ_menu = url_for('cardPerson')
        #     return render_template("cardPerson.html", weeks=cal , title="Card person", menu=menu, activ_menu=activ_menu)
    activ_menu = url_for('cardPerson')
    return render_template("cardPerson.html",weeks=week,title="Card person",menu=menu,activ_menu=activ_menu)

@app.route("/persons")
def persons():
    users = db_query("SELECT * FROM users", fetch=True)

    activ_menu = url_for('persons')
    # dictUsers = {
    #     "id": {
    #         "name": name,
    #         "lastname": lastname,
    #         "surname": surname,
    #         "phone": phone,
    #         "email": email,
    #         "address": address,
    #         "room": room
    #     }
    #
    # }
    return render_template("persons.html",menu=menu,activ_menu=activ_menu,users=users)

@app.route("/profile/<username>")
def profile(username):
    return f"Пользыватель: {username}"

# with app.test_request_context():
#     print(url_for('index'))
#     print(url_for('about'))

if __name__ == "__main__":
    app.run(debug=True)