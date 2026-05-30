import os
import glob

templates_dir = os.path.join(os.path.dirname(__file__), 'user', 'templates')

old_pattern = """    {% if request.session.type == 'admin' %} {% include 'admin_menu.html' %}
    {% elif request.session.type == 'caretaker' %} {% include 'caretaker_menu.html' %}
    {% elif request.session.type == 'user' %} {% include 'user_menu.html' %}
    {% endif %}"""

new_pattern = """    {% if request.session.type == 'caretaker' %} {% include 'caretaker_menu.html' %}
    {% elif request.session.type == 'user' %} {% include 'user_menu.html' %}
    {% endif %}"""

# Also handle the viewemergencycontact variant with different indentation
old_pattern2 = """  {% if request.session.type == 'admin' %} {% include 'admin_menu.html' %}
    {% elif request.session.type == 'caretaker' %} {% include 'caretaker_menu.html' %}
    {% elif request.session.type == 'user' %} {% include 'user_menu.html' %}
    {% endif %}"""

new_pattern2 = """  {% if request.session.type == 'caretaker' %} {% include 'caretaker_menu.html' %}
    {% elif request.session.type == 'user' %} {% include 'user_menu.html' %}
    {% endif %}"""

count = 0
for filepath in glob.glob(os.path.join(templates_dir, '*.html')):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if 'admin_menu' in content:
        new_content = content.replace(old_pattern, new_pattern)
        new_content = new_content.replace(old_pattern2, new_pattern2)
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            count += 1
            print(f"Updated: {os.path.basename(filepath)}")
        else:
            print(f"PATTERN NOT FOUND in: {os.path.basename(filepath)}")

print(f"\nTotal files updated: {count}")
