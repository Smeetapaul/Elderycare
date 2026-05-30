import os
import re

templates_dir = os.path.join(os.path.dirname(__file__), 'user', 'templates')

caretaker_templates = [
    'viewelderprofile.html',
    'viewhealthvitalrecord.html',
    'medication.html',
    'medicationreminder.html',
    'viewdoctorappointmentc.html',
    'healthalert.html',
    'dailyactivitylog.html',
    'emergencycontact.html',
    'caretaker_home.html'
]

user_templates = [
    'elderprofile.html',
    'healthvitalrecord.html',
    'viewmedication.html',
    'viewmedicationreminder.html',
    'doctorappointment.html',
    'viewhealthalert.html',
    'viewdailyactivitylog.html',
    'viewemergencycontact.html',
    'user_home.html'
]

# Regex pattern to match any combination of old includes
# This matches {% if request.session.type == 'caretaker' %} ... {% endif %} and similar
pattern = re.compile(
    r'{%\s*if\s+request\.session\.type.*?{%\s*endif\s*%}', 
    re.DOTALL
)

def update_templates(template_list, include_tag):
    for filename in template_list:
        filepath = os.path.join(templates_dir, filename)
        if not os.path.exists(filepath):
            print(f"File not found: {filename}")
            continue
            
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check if the exact include tag is already there without conditionals
        if include_tag in content and '{% if request.session.type' not in content:
            print(f"Already updated: {filename}")
            continue

        # Replace the conditional block with the hardcoded include
        new_content = pattern.sub(include_tag, content)
        
        # If the conditional block wasn't found, maybe it just has a stray include
        if new_content == content:
            # Let's clean up any single includes that might be wrong
            new_content = re.sub(r'{%\s*include\s+[\'"].*?menu\.html[\'"]\s*%}', include_tag, new_content)
            
            # If still no change, inject after <body>
            if new_content == content and include_tag not in content:
                new_content = re.sub(r'(<body[^>]*>)', r'\1\n' + include_tag, content)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filename} -> {include_tag}")

print("Updating Caretaker Templates...")
update_templates(caretaker_templates, "{% include 'caretaker_menu.html' %}")

print("\nUpdating User Templates...")
update_templates(user_templates, "{% include 'user_menu.html' %}")

print("\nDone.")
