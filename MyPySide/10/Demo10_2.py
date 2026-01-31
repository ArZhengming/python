import pymysql

dbName="testing"
charset='UTF-8'
con=pymysql.connect(host='127.0.0.1',port=3306,user='root',password='Li888999',database=dbName)
cur=con.cursor()

cur.execute('''CREATE TABLE score (ID integer,name text,语文 real,数学 real)''')
con.commit()
con.close()