from flask import Flask #Flask = class
import pandas as pd

app = Flask(__name__) #creates the web app

@app.route("/")
def show_csv():
    df = pd.read_csv("test.csv")
    return df.to_html()

if __name__ == "__main__":
    app.run(debug=True)

    



