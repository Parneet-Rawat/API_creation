from flask import Flask, request,render_template
from pymongo.mongo_client import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

uri = os.getenv("uri")
# Create a new client and connect to the server
client = MongoClient(uri)

db = client.Practice1

collection = db["Signin-details"]


app = Flask(__name__)



@app.route('/')
def home():
    return render_template('index.html')

@app.route('/signup', methods=['POST'])
def signup():
    username = request.form.get('username')
    password = request.form.get('password')
    
    form_data = dict(request.form)
    collection.insert_one(form_data)
    
    return form_data
    # Here you would typically save the user data to a database
    # For demonstration, we'll just return a success message



# @app.route('/second')
# def second():

# @app.route('/logic/<name>')
# def logic(name):
#     length = len(name)
#     if length > 5:
#         return name +''+ "name too long"
#     else:
#         return name +''+ "nice name"
    
# @app.route('/logic2/<a>/<b>')
# def logic2(a,b):
#     answer = int(a)+int(b)
#     result = {'ans' : answer}
#     return result
     
# @app.route ('/logic3')
# def logic3():
#     name = request.values.get('name')
#     age = request.values.get('age')
    
#     result = {'name':name,
#               'age':age}
#     return result

if __name__ == '__main__':
    app.run(debug = True)