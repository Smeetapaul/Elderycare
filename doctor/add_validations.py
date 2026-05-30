import os
import re

templates_dir = os.path.join(os.path.dirname(__file__), 'user', 'templates')

for filename in os.listdir(templates_dir):
    if not filename.endswith('.html'):
        continue
        
    filepath = os.path.join(templates_dir, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content
    
    # Add simple required attribute to input tags (except submit/hidden/checkbox/radio/button)
    def add_required(match):
        tag = match.group(0)
        # Skip if already required
        if 'required' in tag:
            return tag
        # Skip specific types
        if re.search(r'type=["\']?(submit|hidden|checkbox|radio|button)["\']?', tag, re.I):
            return tag
        # Insert required before closing >
        return tag[:-1] + ' required>'
        
    content = re.sub(r'<input\b[^>]*>', add_required, content)
    content = re.sub(r'<select\b[^>]*>', add_required, content)
    content = re.sub(r'<textarea\b[^>]*>', add_required, content)
    
    # Add alert_msg to registration.html, caretaker_home.html, user_home.html
    if filename in ['registration.html', 'caretaker_home.html', 'user_home.html']:
        if '{% if alert_msg %}' not in content:
            alert_script = '\n{% if alert_msg %}\n<script>alert("{{ alert_msg }}");</script>\n{% endif %}\n</body>'
            content = content.replace('</body>', alert_script)

    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filename}")
