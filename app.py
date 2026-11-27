from flask import Flask, request,render_template

app=Flask(__name__)

"""# @app.route('/')
# def home():
#     return "HELLO FROM FLASK"

# @app.route('/search')
# def search():
#     name=request.args.get('name','Guest')
#     return f"Hello,{name}. You are in search page"
# @app.route('/subject')
# def subject():
#     subject=request.args.get('subject','No Subject')
#     teacher=request.args.get('teacher','No Teacher')
#     return f"Subject:{subject}. Teacher:{teacher}"

# @app.route('/about') #defined static route
# def about():
#     return "You are in about page"

# @app.route('/user/<username>') #defined dynamic route
# def user(username):
#     return f"Hello,{username}" 

# @app.route('/user/<username>/<int:age>/<float:weight>') #defined dynamic route with type conversion
# def user_with_age(username,age,weight):
#     return f"Hello,{username}. You are {age} years old and weigh {weight} kg"

# @app.route('/')
# def home():
#     return "<h1>HELLO FROM FLASK</h1>" normal way to return html content
"""
@app.route('/')
def home():
    name="Mohit"
    age=25
    
    return render_template('index.html',name=name,age=age) #using template to return html content



if __name__=='__main__':
    app.run(debug=True)