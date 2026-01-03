from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Lung Cancer Prediction</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #eef2f3;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }

        .container {
            background-color: white;
            padding: 25px;
            width: 420px;
            border-radius: 10px;
            box-shadow: 0 0 12px rgba(0,0,0,0.2);
        }

        h2 {
            text-align: center;
            color: #333;
        }

        input, select, button {
            width: 100%;
            padding: 8px;
            margin-top: 8px;
            font-size: 14px;
        }

        button {
            background-color: #007bff;
            color: white;
            border: none;
            cursor: pointer;
            margin-top: 15px;
        }

        button:hover {
            background-color: #0056b3;
        }

        .result {
            margin-top: 15px;
            text-align: center;
            font-weight: bold;
            color: green;
        }
    </style>
</head>

<body>

<div class="container">
    <h2>Lung Cancer Prediction</h2>

    <form method="POST">
        <select name="gender">
            <option value="male">Male</option>
            <option value="female">Female</option>
        </select>

        <input type="number" placeholder="Age" name="age" required>
        <input type="number" placeholder="Smoking (0/1)" name="smoking" required>
        <input type="number" placeholder="Yellow Fingers (0/1)" name="yellow_fingers" required>
        <input type="number" placeholder="Anxiety (0/1)" name="anxiety" required>
        <input type="number" placeholder="Peer Pressure (0/1)" name="peer_pressure" required>
        <input type="number" placeholder="Chronic Disease (0/1)" name="chronic_disease" required>
        <input type="number" placeholder="Fatigue (0/1)" name="fatigue" required>
        <input type="number" placeholder="Allergy (0/1)" name="allergy" required>
        <input type="number" placeholder="Wheezing (0/1)" name="wheezing" required>
        <input type="number" placeholder="Alcohol (0/1)" name="alcohol" required>
        <input type="number" placeholder="Coughing (0/1)" name="coughing" required>
        <input type="number" placeholder="Shortness of Breath (0/1)" name="shortness_of_breath" required>
        <input type="number" placeholder="Swallowing Difficulty (0/1)" name="swallowing" required>
        <input type="number" placeholder="Chest Pain (0/1)" name="chest_pain" required>

        <button type="submit">Submit</button>
    </form>

    {% if submitted %}
        <div class="result">Form submitted successfully!</div>
    {% endif %}
</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    submitted = False
    if request.method == "POST":
        submitted = True  # only frontend handling

    return render_template_string(HTML, submitted=submitted)


if __name__ == "__main__":
    app.run(debug=True)
