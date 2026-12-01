from flask import Flask, render_template, request, jsonify
import speech_recognition as sr
import pyttsx3
import datetime
import math
import re
from basic_calculation import add, sub, multiply, divide
from functions_for_power_calculation import find_sqrt, cube_root, power, square, cube
from factorial import fact
from trigonometry import sin_value, sinh_value, cos_value, cosh_value, tan_value, tanh_value, log
from multilingual import LANGUAGE_LOCALES, localize_response, normalize_command

app = Flask(__name__)

# Function to process commands
def process_command(command, language="en"):
    if language not in LANGUAGE_LOCALES:
        return "Unsupported language"
    normalized_command = normalize_command(command, language)
    response = _process_english_command(normalized_command)
    return localize_response(response, language)


def _process_english_command(command):
    try:
        command = command.lower()
        if "(" in command or ")" in command or re.search(
            r"\d\s*[+*/]\s*-?\d|\d\s*-\s*\d", command
        ):
            sanitized_command = re.sub(r"[^0-9+\-*/(). ]", "", command)
            try:
                res = eval(sanitized_command, {"__builtins__": None}, {"math": math})
                res = round(res,3)
                return f"Result is: {res}"
            except Exception as e:
                return f"Error in evaluating expression: {str(e)}"

        if re.search(r"\b(?:sum|add|addition|plus)\b", command):
            res = add(list(map(str, re.findall(r"[-+]?\d*\.?\d+", command))))
            return f"Total is: {res}"
        if re.search(r"\b(?:minus|subtract|subtraction)\b", command):
            nums = re.findall(r"[-+]?\d*\.?\d+", command)
            if re.search(r"\bsubtract\b.*\bfrom\b", command) and len(nums) >= 2:
                nums[0], nums[1] = nums[1], nums[0]
            res = sub(nums)
            return f"Result is: {res}"
        if re.search(r"\b(?:multiply|multiplied|multiplication|product|times|time|x)\b", command):
            res = multiply(list(map(str, re.findall(r"[-+]?\d*\.?\d+", command))))
            return f"Product is: {res}"
        if re.search(r"\b(?:divide|divided|division|over)\b", command):
            nums = re.findall(r"[-+]?\d*\.?\d+", command)
            if len(nums) < 2:
                return "Please provide two numbers to divide."
            res = divide(nums)
            return f"Result is: {res}"
        if "square root" in command:
            res = find_sqrt(list(map(str, re.findall(r"[-+]?\d*\.?\d+", command))))
            return f"Square root is: {res}"
        if "square" in command:
            res = square(list(map(str, re.findall(r"[-+]?\d*\.?\d+", command))))
            return f"Square is: {res}"
        if "cube of" in command:
            res = cube(list(map(str, re.findall(r"[-+]?\d*\.?\d+", command))))
            return f"Cube is {res}"
        if "is to the power" in command or "power" in command or "^" in command:
            res = power(list(map(str, re.findall(r"[-+]?\d*\.?\d+", command))))
            return f"Result is {res}"
        if "cube root" in command:
            res = cube_root(list(map(str, re.findall(r"[-+]?\d*\.?\d+", command))))
            return f"Cube root is: {res}"
        if "factorial" in command:
            res = fact(list(map(str, re.findall(r"[-+]?\d*\.?\d+", command))))
            return f"Factorial is: {res}"
        if re.search("Hyperbolic sin", command):
            res = sinh_value(list(map(str, re.findall(r"[-+]?\d*\.?\d+", command))))
            return f"Hyperbolic sine is: {res}"
        if re.search("hyperbolic cos", command):
            res = cosh_value(list(map(str, re.findall(r"[-+]?\d*\.?\d+", command))))
            return f"Hyperbolic cos is: {res}"
        if re.search("Hyperbolic tan", command):
            res = tanh_value(list(map(str, re.findall(r"[-+]?\d*\.?\d+", command))))
            return f"Hyperbolic tan is: {res}"
        if re.search("sin", command):
            res = sin_value(list(map(str, re.findall(r"[-+]?\d*\.?\d+", command))))
            return f"Sine value is: {res}"
        if re.search("cos", command):
            res = cos_value(list(map(str, re.findall(r"[-+]?\d*\.?\d+", command))))
            return f"Cos value is: {res}"
        if re.search("tan", command):
            res = tan_value(list(map(str, re.findall(r"[-+]?\d*\.?\d+", command))))
            return f"Tan value is: {res}"
        if re.search("log of", command):
            num = list(map(str, re.findall(r"[-+]?\d*\.?\d+", command)))
            res = log(num)
            return f"Log of {num[0]} base {num[1]} is: {res}"
        return "Command not recognized"
    except Exception as e:
        return f"Error: {str(e)}"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    data = request.get_json()
    if not isinstance(data, dict):
        return jsonify({"response": "Invalid request body"}), 400

    command = data.get("command", "")
    language = data.get("language", "en")
    if (
        not isinstance(command, str)
        or not isinstance(language, str)
        or language not in LANGUAGE_LOCALES
    ):
        return jsonify({"response": "Unsupported command or language"}), 400

    result = process_command(command, language)
    return jsonify({"response": result})

if __name__ == "__main__":
    app.run(debug=True)
