import os
from datetime import datetime
import random
import string
import json
import uuid
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

def _ensure_dir(folder_path):
    os.makedirs(folder_path, exist_ok=True)

def _now_ms():
    return datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:3]

def _alnum(n):
    return "".join(random.choices(string.ascii_letters + string.digits, k=n))

def _numeric(n):
    return "".join(random.choices(string.digits, k=n))

def _loweralpha(n):
    return "".join(random.choices(string.ascii_lowercase, k=n))

def create_text_file_size_in_mb(folder_path, tc_number, size_in_mb):
    _ensure_dir(folder_path)
    file_name = f"Text_{tc_number}_{_now_ms()}.txt"
    file_path = os.path.join(folder_path, file_name)
    base = f"TC Number: {tc_number}. This is a text file. " + _alnum(10) + _numeric(5) + datetime.now().isoformat()
    chunk = 1024 * 1024
    pad = max(chunk - len(base), 0)
    filler = _alnum(pad) if pad > 0 else ""
    with open(file_path, "w", encoding="utf-8") as f:
        for _ in range(size_in_mb):
            f.write(base + filler)
    return file_name

def create_text_file_size_in_kb(folder_path, tc_number, size_in_kb):
    _ensure_dir(folder_path)
    file_name = f"Text_{tc_number}_{_now_ms()}.txt"
    file_path = os.path.join(folder_path, file_name)
    base = f"TC Number: {tc_number}. This is a text file. " + _alnum(10) + _numeric(5) + datetime.now().isoformat()
    chunk = 1024
    pad = max(chunk - len(base), 0)
    filler = _alnum(pad) if pad > 0 else ""
    with open(file_path, "w", encoding="utf-8") as f:
        for _ in range(size_in_kb):
            f.write(base + filler)
    return file_name

def create_text_file(folder_path, tc_number):
    _ensure_dir(folder_path)
    file_name = f"Text_{tc_number}_{_now_ms()}.txt"
    file_path = os.path.join(folder_path, file_name)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(f"TC Number: {tc_number}. This is a text file. ")
        f.write(_alnum(10) + _numeric(5))
        f.write(datetime.now().isoformat())
    return file_name

def create_text_file_with_specific_file_name(folder_path, file_name):
    _ensure_dir(folder_path)
    file_path = os.path.join(folder_path, file_name)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("")
    return file_name

def create_json_file(folder_path, tc_number):
    _ensure_dir(folder_path)
    file_name = f"JSON_{tc_number}_{_now_ms()}.json"
    file_path = os.path.join(folder_path, file_name)
    data = {
        "type": "JSON File",
        "createdAt": _now_ms(),
        "message": f"{tc_number} Hello, this is a json file.",
        "data": _alnum(10) + _numeric(5),
    }
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return file_name

def create_json_file_from_string(folder_path, tc_number, json_string):
    _ensure_dir(folder_path)
    file_name = f"JSON_{tc_number}_{_now_ms()}.json"
    file_path = os.path.join(folder_path, file_name)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(json_string)
    return file_name

def _rand_image(width, height):
    img = Image.new("RGBA", (width, height))
    px = img.load()
    for y in range(height):
        for x in range(width):
            px[x, y] = (random.randint(0,255), random.randint(0,255), random.randint(0,255), random.randint(0,255))
    return img

def create_jpeg_file(width, height, folder_path, tc_number):
    _ensure_dir(folder_path)
    file_name = f"JPEG_{tc_number}_{_now_ms()}.jpeg"
    file_path = os.path.join(folder_path, file_name)
    img = _rand_image(width, height).convert("RGB")
    img.save(file_path, format="JPEG")
    return file_name

def create_jpg_file(width, height, folder_path, tc_number):
    _ensure_dir(folder_path)
    file_name = f"JPG_{tc_number}_{_now_ms()}.jpg"
    file_path = os.path.join(folder_path, file_name)
    img = _rand_image(width, height).convert("RGB")
    img.save(file_path, format="JPEG")
    return file_name

def create_png_file(width, height, folder_path, tc_number):
    _ensure_dir(folder_path)
    file_name = f"PNG_{tc_number}_{_now_ms()}.png"
    file_path = os.path.join(folder_path, file_name)
    img = _rand_image(width, height)
    img.save(file_path, format="PNG")
    return file_name

def create_pdf_file(folder_path, tc_number):
    _ensure_dir(folder_path)
    file_name = f"PDF_{tc_number}_{_now_ms()}.pdf"
    file_path = os.path.join(folder_path, file_name)
    c = canvas.Canvas(file_path, pagesize=A4)
    text = f"{tc_number} This is a PDF file. {_now_ms()} {_alnum(10)}{_numeric(5)}"
    c.setFont("Helvetica", 12)
    c.drawString(40, 800, text)
    c.showPage()
    c.save()
    return file_name

def create_html_file(folder_path, tc_number):
    _ensure_dir(folder_path)
    file_name = f"HTML_{tc_number}_{_now_ms()}.html"
    file_path = os.path.join(folder_path, file_name)
    t = _now_ms()
    html = []
    html.append("<html>\n")
    html.append(f'<div id="text">{tc_number} This is some html version_{t} {_alnum(10)}{_numeric(5)}</div>\n')
    html.append('<button id="button">push</button>\n')
    html.append("<script>\n")
    html.append("var button=document.getElementById(\"button\");\n")
    html.append("var text=document.getElementById(\"text\");\n")
    html.append("button.addEventListener(\"click\",function(){if(text.style.color===\"red\"){text.style.color=\"green\";}else{text.style.color=\"red\";}});\n")
    html.append("</script>\n")
    html.append("</html>\n")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("".join(html))
    return file_name

def create_csv_file(folder_path, tc_number):
    _ensure_dir(folder_path)
    file_name = f"CSV_{tc_number}_{_now_ms()}.csv"
    file_path = os.path.join(folder_path, file_name)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("id,name,age\n")
        for i in range(1, 6):
            f.write(f"{i},Name_{_alnum(5)},{random.randint(20, 50)}\n")
    return file_name

def create_xml_file(folder_path, tc_number):
    _ensure_dir(folder_path)
    file_name = f"XML_{tc_number}_{_now_ms()}.xml"
    file_path = os.path.join(folder_path, file_name)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        f.write(f'<note>\n')
        f.write(f'  <to>User_{_alnum(5)}</to>\n')
        f.write(f'  <from>Tester_{_alnum(5)}</from>\n')
        f.write(f'  <heading>Reminder</heading>\n')
        f.write(f'  <body>This is XML file for TC {tc_number} {_now_ms()}</body>\n')
        f.write(f'</note>\n')
    return file_name

def create_docker_file(folder_path, tc_number):
    _ensure_dir(folder_path)
    file_name = f"Dockerfile_{tc_number}_{_now_ms()}.dockerfile"
    file_path = os.path.join(folder_path, file_name)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("FROM python:3.8-slim\n")
        f.write("WORKDIR /app\n")
        f.write("COPY . /app\n")
        f.write('CMD ["python", "app.py"]\n')
    return file_name

def create_yaml_file(folder_path, tc_number):
    _ensure_dir(folder_path)
    file_name = f"YAML_{tc_number}_{_now_ms()}.yaml"
    file_path = os.path.join(folder_path, file_name)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(f"tc_number: {tc_number}\n")
        f.write(f"description: This is a YAML file {_now_ms()}\n")
        f.write("items:\n")
        for i in range(1, 6):
            f.write(f"  - item_{i}: {_alnum(5)}\n")
    return file_name

def create_python_file(file_contents, folder_path, tc_number):
    _ensure_dir(folder_path)
    file_name = f"Python_{tc_number}_{_now_ms()}.py"
    file_path = os.path.join(folder_path, file_name)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(file_contents)
    return file_name

def create_large_text_file(directory, test_id, size_kb):
    """Create a text file of specified size in KB"""
    os.makedirs(directory, exist_ok=True)
    file_name = f"large_text_{test_id}_{size_kb}kb.txt"
    file_path = os.path.join(directory, file_name)
    
    # Generate content to reach the desired size
    content = "This is test content for a large file. " * 100
    target_size = size_kb * 1024
    
    with open(file_path, 'w') as f:
        while f.tell() < target_size:
            f.write(content)
    
    return file_name

def create_large_json_file(directory, test_id, size_kb):
    """Create a JSON file of specified size in KB"""
    os.makedirs(directory, exist_ok=True)
    file_name = f"large_json_{test_id}_{size_kb}kb.json"
    file_path = os.path.join(directory, file_name)
    
    # Create a JSON structure with repeated data
    base_obj = {"id": str(uuid.uuid4()), "data": "x" * 100, "test": test_id}
    target_size = size_kb * 1024
    
    with open(file_path, 'w') as f:
        f.write('{"items": [')
        first = True
        while f.tell() < target_size - 100:  # Leave room for closing
            if not first:
                f.write(',')
            f.write(str(base_obj).replace("'", '"'))
            first = False
        f.write(']}')
    
    return file_name

def create_large_csv_file(directory, test_id, size_kb):
    """Create a CSV file of specified size in KB"""
    os.makedirs(directory, exist_ok=True)
    file_name = f"large_csv_{test_id}_{size_kb}kb.csv"
    file_path = os.path.join(directory, file_name)
    
    target_size = size_kb * 1024
    
    with open(file_path, 'w') as f:
        f.write("id,name,email,data\n")
        row_num = 1
        while f.tell() < target_size:
            f.write(f"{row_num},Test User {row_num},test{row_num}@example.com,{'x' * 50}\n")
            row_num += 1
    
    return file_name

def create_large_xml_file(directory, test_id, size_kb):
    """Create an XML file of specified size in KB"""
    os.makedirs(directory, exist_ok=True)
    file_name = f"large_xml_{test_id}_{size_kb}kb.xml"
    file_path = os.path.join(directory, file_name)
    
    target_size = size_kb * 1024
    
    with open(file_path, 'w') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<root>\n')
        item_num = 1
        while f.tell() < target_size - 100:  # Leave room for closing tag
            f.write(f'  <item id="{item_num}">{"x" * 100}</item>\n')
            item_num += 1
        f.write('</root>')
    
    return file_name

def create_large_html_file(directory, test_id, size_kb):
    """Create an HTML file of specified size in KB"""
    os.makedirs(directory, exist_ok=True)
    file_name = f"large_html_{test_id}_{size_kb}kb.html"
    file_path = os.path.join(directory, file_name)
    
    target_size = size_kb * 1024
    
    with open(file_path, 'w') as f:
        f.write('<!DOCTYPE html>\n<html><head><title>Test</title></head><body>\n')
        while f.tell() < target_size - 100:
            f.write(f'<p>This is test content paragraph with data: {"x" * 100}</p>\n')
        f.write('</body></html>')
    
    return file_name

def create_binary_file(directory, test_id, size_kb):
    """Create a binary file of specified size in KB"""
    os.makedirs(directory, exist_ok=True)
    file_name = f"binary_file_{test_id}_{size_kb}kb.bin"
    file_path = os.path.join(directory, file_name)
    
    target_size = size_kb * 1024
    
    with open(file_path, 'wb') as f:
        while f.tell() < target_size:
            f.write(b'\x00\x01\x02\x03\x04\x05\x06\x07\x08\x09' * 10)
    
    return file_name
