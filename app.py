from flask import Flask,render_template,request
import mysql.connector

app=Flask(__name__)

#route for register.html page
@app.route('/')
def Home():
    return render_template('register.html')

#route for collecting data from form and insert into db
@app.route('/register',methods=['POST'])
def StudentRegister():
    #establish the connection
    mydb=mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='college'
    )

    #collecting data from form
    sid=request.form['sid']
    sname=request.form['sname']
    sbranch=request.form['sbranch']
    smarks=request.form['smarks']
    spno=request.form['spno']


    #create cursor object and execute quaries and commit
    cursor=mydb.cursor()
    cursor.execute('insert into studentpfs(sid,sname,sbranch,smarks,spno)values(%s,%s,%s,%s,%s)',(sid,sname,sbranch,smarks,spno))
    mydb.commit() #to save the data in db
    cursor.close()
    return f"Student Registered Successfully...! <br><br ><a href='/'>New Registration</a> <br></br> <a href='/view'>View Data</a>"

#route for send data to html
@app.route('/view')
def SendData():
    #establish the connection
    mydb=mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='college',
    )
    
    #create cursor object and execute quaries and commit
    cursor=mydb.cursor()
    cursor.execute('select * from studentpfs')
    data=cursor.fetchall()
    cursor.close()
    return render_template('view.html',students=data)
    

  
if __name__ == '__main__':
    app.run(debug=True)