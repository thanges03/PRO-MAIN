from flask import Flask, render_template, flash, request, session, send_file

import mysql.connector

app = Flask(__name__)
app.config['DEBUG']
app.config['SECRET_KEY'] = '789546321452145a'


@app.route("/")
def home():
    return render_template('index.html')


@app.route("/AdminLogin")
def AdminLogin():
    return render_template('AdminLogin.html')


@app.route("/adminlogin", methods=['GET', 'POST'])
def adminlogin():
    if request.method == 'POST':
        if request.form['uname'] == 'admin' and request.form['pas'] == 'admin':
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM regtb ")
            data = cur.fetchall()
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM staffdb")
            data1 = cur.fetchall()
            flash("Your are Logged In...!")
            return render_template('AdminHome.html', data=data, data1=data1)
        else:
            flash("Username or Password is wrong")
            return render_template('AdminLogin.html')



@app.route("/AdminHome")
def AdminHome():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb ")
    data = cur.fetchall()
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM staffdb")
    data1 = cur.fetchall()
    return render_template('AdminHome.html',data=data,data1=data1)


@app.route("/Remove", methods=['GET'])
def Remove():
    pid = request.args.get('id')
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
    cursor = conn.cursor()
    cursor.execute("Delete from regtb  where sid='" + pid + "'")
    conn.commit()
    conn.close()
    flash('Student Removed')
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb ")
    data = cur.fetchall()
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM staffdb")
    data1 = cur.fetchall()
    return render_template('AdminHome.html', data=data, data1=data1)



@app.route("/NewUser")
def NewUser():
    return render_template('NewUser.html')


@app.route("/newuser", methods=['GET', 'POST'])
def newuser():
    if request.method == 'POST':

        regno = request.form['regno']
        sname = request.form['sname']
        department = request.form['department']
        sec = request.form['sec']
        mobile = request.form['mob']
        email = request.form['email']
        add = request.form['add']
        uname = request.form['uname']
        pas = request.form['pas']
        year = request.form['year']



        # ---------- DATABASE ----------
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="1descriptiveanswerdb"
        )
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM regtb WHERE UserName=%s AND RegNo=%s",
            (uname, regno)
        )
        data = cursor.fetchone()

        if data is None:
            cursor.execute(
                """INSERT INTO regtb
                VALUES ('',%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                (sname, department, sec, mobile, email, add,
                 uname, pas, year, regno)
            )
            conn.commit()
            conn.close()
            flash("Student Registered Successfully ")
            return render_template("UserLogin.html")


        else:
            flash("Already Registered ")

    return render_template("NewUser.html")



@app.route("/UserLogin")
def UserLogin():
    return render_template('UserLogin.html')




@app.route("/userlogin", methods=['GET', 'POST'])
def userlogin():
    if request.method == 'POST':
        uname = request.form['uname']
        pas = request.form['pas']
        session['uname'] = request.form['uname']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
        cursor = conn.cursor()
        cursor.execute("SELECT * from regtb where UserName='" + uname + "' and Password='" + pas + "'")
        data = cursor.fetchone()
        if data is None:
            flash("Username or Password is wrong...!")
            return render_template('UserLogin.html')
        else:


            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM regtb where UserName='" + uname + "' and Password='" + pas + "'")
            data = cur.fetchall()
            flash("Your are Logged In...!")

            return render_template('UserHome.html', data=data)



@app.route("/UserHome")
def UserHome():
    uname = session['uname']
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb where Username='"+ uname +"'")
    data = cur.fetchall()
    return render_template('UserHome.html',data=data)

################################
@app.route("/addstaff")
def addstaff():
    return render_template('Add_Staff.html')


@app.route("/ADDSTAFF", methods=['GET', 'POST'])
def ADDSTAFF():
    if request.method == 'POST':

        sname = request.form['sname']
        department = request.form['department']
        sec = request.form['sec']
        mobile = request.form['mob']
        email = request.form['email']
        add = request.form['add']
        uname = request.form['uname']
        pas = request.form['pas']



        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO staffdb VALUES ('','" + sname + "','" + department + "','" + sec + "','" + mobile + "','" + email + "','" + add + "','" +uname  + "','"+pas+"')")
        conn.commit()
        conn.close()
        flash("Staff Added Successfully ")
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
        cur = conn.cursor()
        cur.execute("SELECT * FROM regtb ")
        data = cur.fetchall()
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
        cur = conn.cursor()
        cur.execute("SELECT * FROM staffdb ")
        data1 = cur.fetchall()
        return render_template('AdminHome.html', data=data, data1=data1)





@app.route("/sRemove", methods=['GET'])
def sRemove():
    pid = request.args.get('id')
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
    cursor = conn.cursor()
    cursor.execute("Delete from staffdb  where id='" + pid + "'")
    conn.commit()
    conn.close()

    flash('Staff Removed')
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb ")
    data = cur.fetchall()
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM staffdb ")
    data1 = cur.fetchall()
    return render_template('AdminHome.html', data=data, data1=data1)



@app.route("/stafflogin")
def stafflogin():
    return render_template('StaffLogin.html')

@app.route("/STAFFLOGIN", methods=['GET', 'POST'])
def STAFFLOGIN():
    if request.method == 'POST':
        uname = request.form['uname']
        pas = request.form['pas']
        session['uname'] = request.form['uname']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
        cursor = conn.cursor()
        cursor.execute("SELECT * from staffdb where username='" + uname + "' and password='" + pas + "'")
        data = cursor.fetchone()
        if data is None:
            flash("Username or Password is wrong...!")
            return render_template('StaffLogin.html')
        else:


            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM staffdb where username='" + uname + "' and password='" + pas + "'")
            data = cur.fetchall()
            flash("Your are Logged In...!")

            return render_template('StaffHome.html', data=data)


@app.route("/StaffHome")
def StaffHome():
    uname = session['uname']
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM staffdb where username='"+ uname +"'")
    data = cur.fetchall()
    return render_template('StaffHome.html',data=data)

#####
@app.route("/addquestion")
def addquestion():
    return render_template('Add_Question.html')



@app.route("/ADDQUESTION", methods=['GET', 'POST'])
def ADDQUESTION():
    if request.method == 'POST':

        q1 = request.form['q1']
        a1 = request.form['a1']
        q2 = request.form['q2']
        a2 = request.form['a2']
        q3 = request.form['q3']
        a3 = request.form['a3']
        q4 = request.form['q4']
        a4 = request.form['a4']
        q5 = request.form['q5']
        a5 = request.form['a5']

        conn = mysql.connector.connect(
            user='root',
            password='',
            host='localhost',
            database='1descriptiveanswerdb'
        )
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO question_answers VALUES "
            "('',"
            "'" + q1 + "','" + a1 + "',"
            "'" + q2 + "','" + a2 + "',"
            "'" + q3 + "','" + a3 + "',"
            "'" + q4 + "','" + a4 + "',"
            "'" + q5 + "','" + a5 + "')"
        )

        conn.commit()
        conn.close()
        flash("Questions Added Successfully")
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
        cur = conn.cursor()
        cur.execute("SELECT * FROM  question_answers ")
        data = cur.fetchall()

        return render_template('View_Question.html', data=data)




@app.route("/View_Question")
def View_Question():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM  question_answers ")
    data = cur.fetchall()
    return render_template('View_Question.html',data=data)




@app.route("/qRemove", methods=['GET'])
def qRemove():
    pid = request.args.get('id')
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
    cursor = conn.cursor()
    cursor.execute("Delete from question_answers  where id='" + pid + "'")
    conn.commit()
    conn.close()

    flash('Questions Removed')
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1descriptiveanswerdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM  question_answers ")
    data = cur.fetchall()
    return render_template('View_Question.html', data=data)










if __name__ == '__main__':
    app.run(debug=True, use_reloader=True)