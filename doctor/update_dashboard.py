import os
import re

files_to_update = [
    'index.html',
    'caretaker_home.html',
    'user_home.html'
]

templates_dir = os.path.join(os.path.dirname(__file__), 'user', 'templates')

for filename in files_to_update:
    filepath = os.path.join(templates_dir, filename)
    if not os.path.exists(filepath):
        print(f"Skipping {filename}, not found.")
        continue
        
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update Hero Titles
    if filename == 'caretaker_home.html':
        content = re.sub(
            r'Care that<br>\s*<span class="accent">connects</span> people<br>\s*<span class="italic-line">and heals lives</span>',
            r'Welcome to<br>\n                <span class="accent">Caretaker Dashboard</span><br>\n                <span class="italic-line">Welcome, {{ request.session.username }}</span>',
            content
        )
    elif filename == 'user_home.html':
        content = re.sub(
            r'Care that<br>\s*<span class="accent">connects</span> people<br>\s*<span class="italic-line">and heals lives</span>',
            r'Welcome to<br>\n                <span class="accent">User Dashboard</span><br>\n                <span class="italic-line">Welcome, {{ request.session.username }}</span>',
            content
        )

    # 2. Replace Administrators card with Users card
    old_admin_card = """<div class="role-icon">🏥</div>
          <h3>Administrators</h3>
          <p>Oversee every aspect of your facility — staff, patients, and compliance — from a single unified panel.</p>
          <ul class="role-perks">
            <li>Full patient roster with status overview</li>
            <li>Staff performance and coverage reports</li>
            <li>Care plan creation and management</li>
            <li>Audit logs and data exports</li>
          </ul>"""
          
    new_user_card = """<div class="role-icon">🧑‍🦳</div>
          <h3>Users & Patients</h3>
          <p>Empower yourself to stay connected with your care team — monitor your health, medications, and daily activities.</p>
          <ul class="role-perks">
            <li>Personalised daily health activity tracking</li>
            <li>Real-time medication and appointment reminders</li>
            <li>Direct communication with your caretaker</li>
            <li>Access to emergency contacts instantly</li>
          </ul>"""
    
    # Try different indentation levels by using regex to match the inner content
    content = re.sub(
        r'<div class="role-icon">🏥</div>\s*<h3>Administrators</h3>.*?</ul>',
        new_user_card,
        content,
        flags=re.DOTALL
    )

    # 3. Replace remaining "staff" text
    content = content.replace("staff activity", "daily activity")
    content = content.replace("staff picked it up", "caretakers picked it up")
    
    # Check for "CareNest Staff"
    content = content.replace(">CareNest Staff<", ">CareNest<")

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
        
    print(f"Updated {filename}")
