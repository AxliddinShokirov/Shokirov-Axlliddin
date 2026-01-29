# -*- coding: utf-8 -*-
input_file = "paradigma2.txt"  # Sening .txt fayling nomi
output_file = "savollar.html"

html_output = ""

with open(input_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

current_question = ""
options = []

for line in lines:
    line = line.strip()
    if not line:
        continue  # bo‘sh satrlarni o'tkazib yuboradi
    
    if line.startswith("++++"):
        # Avvalgi savolni HTML ga qo‘shamiz
        if current_question:
            html_output += f'<p class="ques">{current_question}</p>\n'
            html_output += '<div class="options">\n'
            for opt in options:
                html_output += f'  <span>{opt}</span><br>\n'
            html_output += '</div>\n<hr>\n'
        # yangi savol
        current_question = line[4:].strip()
        options = []

    elif line.startswith("===="):
        opt_text = line[4:].strip()
        if opt_text:  # bo‘sh javobni e’tiborsiz qoldiradi
            options.append(opt_text)

# Oxirgi savolni HTML ga qo‘shish
if current_question:
    html_output += f'<p class="ques">{current_question}</p>\n'
    html_output += '<div class="options">\n'
    for opt in options:
        html_output += f'  <span>{opt}</span><br>\n'
    html_output += '</div>\n<hr>\n'

# HTML faylga yozish
with open(output_file, "w", encoding="utf-8") as f:
    f.write(html_output)

print("HTML fayl yaratildi:", output_file)
