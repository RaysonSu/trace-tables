from flask import Flask, render_template, request
from subprocess import Popen, PIPE

app = Flask(__name__, static_folder="../static", template_folder="../templates")

@app.route("/")
def main_page() -> str:
    return render_template("display.html")

@app.route("/create", methods=["POST"])
def create_table() -> str:
    with open("tmp/in.py", "wb") as file:
        file.write(request.data)

    with open("tmp/in.py") as file:
        print(file.read())
    
    creater = Popen(".venv/bin/python3 py/create_log.py", stdout=PIPE, stderr=PIPE)
    creater.wait(0.1)
    
    if not creater.stderr:
        return "An error happened 3:"
    if (err := creater.stderr.read().decode()) != "":
        return err
    

    
    with open("tmp/log.out") as file:
        parser = Popen(".venv/bin/python3 py/parse_log.py", stdin=file, stdout=PIPE, stderr=PIPE)
    

    with open("tmp/table.txt") as file:
        return file.read()

if __name__ == "__main__":
    app.run(debug=True)