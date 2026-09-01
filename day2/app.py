from flask import Flask
# creating flask instance
app=Flask(__name__)
#home
@app.route("/")
def home():
    return "This is home page"

# contact route
@app.route("/contact")
def contact():
    return "this is contact page"

#main
if __name__ == "__main__":
    app.run(debug=True)