from flask import Flask, render_template_string

app = Flask(__name__)

html_code = """
<!DOCTYPE html>
<html>
<head>
    <title>Be My Valentine 💘</title>
    <style>
        body {
            text-align: center;
            background: linear-gradient(to right, #ff9a9e, #fad0c4);
            font-family: Arial, sans-serif;
            overflow: hidden;
        }

        h1 {
            margin-top: 120px;
            font-size: 40px;
            color: white;
        }

        button {
            padding: 15px 35px;
            font-size: 20px;
            margin: 20px;
            border: none;
            border-radius: 10px;
            cursor: pointer;
        }

        #yesBtn {
            background-color: #ff4d88;
            color: white;
        }

        #noBtn {
            background-color: gray;
            color: white;
            position: absolute;
        }
    </style>
</head>
<body>

<h1>Will you be my Valentine? 💖</h1>

<button id="yesBtn" onclick="sayYes()">YES 💕</button>
<button id="noBtn">NO 💔</button>

<script>
const noBtn = document.getElementById("noBtn");

noBtn.addEventListener("mouseover", function() {
    const x = Math.random() * (window.innerWidth - 100);
    const y = Math.random() * (window.innerHeight - 50);
    noBtn.style.left = x + "px";
    noBtn.style.top = y + "px";
});

function sayYes() {
    document.body.innerHTML = "<h1 style='color:white;margin-top:150px;'>Yaaay!! 💘 You made me the happiest person! ❤️</h1>";
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html_code)

if __name__ == "__main__":
    app.run(debug=True)
