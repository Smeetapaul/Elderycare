
import os, re

style = '''
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
* { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Poppins', sans-serif; }
body {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 100px 20px 40px;
  background: url('https://images.unsplash.com/photo-1588776814546-ec7e9c5c68a0?auto=format&fit=crop&w=1600&q=80') no-repeat center/cover fixed;
  position: relative;
}
body::before { content: ''; position: absolute; inset: 0; background: linear-gradient(rgba(30,40,80,0.75), rgba(120,60,120,0.65)); }
.card {
  position: relative;
  width: 100%;
  max-width: 500px;
  padding: 45px 35px;
  border-radius: 24px;
  background: rgba(255,255,255,0.12);
  backdrop-filter: blur(25px);
  border: 1px solid rgba(255,255,255,0.2);
  box-shadow: 0 15px 50px rgba(0,0,0,0.5);
  text-align: center;
  z-index: 1;
  color: #fff;
}
.card-wide { max-width: 1100px; }
h2 { margin-bottom: 30px; font-weight: 600; letter-spacing: 1px; color: #fff; text-shadow: 0 2px 4px rgba(0,0,0,0.3); }
.input-box { position: relative; margin-bottom: 20px; text-align: left; }
.input-box label { display: block; margin-bottom: 8px; font-size: 13px; color: #ff7eb3; font-weight: 500; letter-spacing: 0.5px; }
.input-box input, .input-box select, .input-box textarea {
  width: 100%; padding: 14px 16px; border: 1px solid rgba(255,255,255,0.1); border-radius: 12px; outline: none;
  background: rgba(255,255,255,0.1); color: #fff; font-size: 14px; transition: 0.3s;
}
.input-box input:focus, .input-box select:focus { background: rgba(255,255,255,0.2); border-color: #ff758c; }
button {
  width: 100%; padding: 15px; border: none; border-radius: 12px;
  background: linear-gradient(135deg,#ff758c,#ff7eb3); color: white;
  cursor: pointer; font-size: 16px; font-weight: 600; transition: 0.3s; margin-top: 15px;
  box-shadow: 0 8px 15px rgba(255,117,140,0.3);
}
button:hover { transform: translateY(-3px); box-shadow: 0 12px 25px rgba(255,117,140,0.5); }

table { width: 100%; border-collapse: separate; border-spacing: 0; background: rgba(255,255,255,0.05); border-radius: 16px; overflow: hidden; margin-top: 20px; }
th, td { padding: 16px; text-align: left; border-bottom: 1px solid rgba(255,255,255,0.05); }
th { background: rgba(255,255,255,0.1); color: #ff7eb3; text-transform: uppercase; font-size: 12px; font-weight: 600; letter-spacing: 1.2px; }
tr:last-child td { border-bottom: none; }
tr:hover { background: rgba(255,255,255,0.08); }
</style>
'''

def process_file(name, is_view=False):
    path = os.path.join('user/templates', name)
    if not os.path.exists(path): return
    
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace head
    content = re.sub(r'<head>.*?</head>', f'<head>\n    <meta charset="UTF-8">\n    <title>CareNest - {name}</title>\n    {style}\n</head>', content, flags=re.DOTALL)
    
    if is_view:
        # Wrap table/center content
        content = re.sub(r'<center>([\s\S]*?)</center>', r'<div class="card card-wide"><h2>\1</h2></div>', content) # Placeholder
        # Re-run a cleaner regex for view pages
        content = re.sub(r'<body>(.*?)<center>([\s\S]*?)</center>(.*?)</body>', 
                         r'<body>\1<div class="card card-wide"><h2>CareNest Data View</h2><div style="overflow-x:auto;">\2</div></div>\3</body>', 
                         content, flags=re.DOTALL)
    else:
        # Better form parsing
        match = re.search(r'<form method="post">(.*?)</form>', content, flags=re.DOTALL)
        if match:
            form_inner = match.group(1)
            # Find all inputs/selects and their preceding labels
            # Regex to find text + tag
            # This is hard because labels are just text.
            # Let's try to find everything between {% csrf_token %} and the end
            inner_clean = form_inner.replace('{% csrf_token %}', '').strip()
            # Split by <br> or just split by tags
            parts = re.split(r'(<input|<select|<textarea)', inner_clean)
            
            new_form_content = '{% csrf_token %}\n'
            for i in range(1, len(parts), 2):
                label_text = parts[i-1].strip().replace('<br>', '').replace(':', '').strip().title()
                if not label_text: label_text = "Field"
                tag_start = parts[i]
                # Find the rest of the tag until >
                tag_rest_match = re.search(r'([^>]*>)', parts[i+1])
                if tag_rest_match:
                    tag_full = tag_start + tag_rest_match.group(1)
                    new_form_content += f'<div class="input-box"><label>{label_text}</label>{tag_full}</div>\n'
            
            new_card = f'<div class="card"><h2>CareNest - {name.replace(".html", "").replace("insert", "").title()}</h2><form method="post">{new_form_content}<button type="submit">Submit Details</button></form></div>'
            content = re.sub(r'<form method="post">.*?</form>', new_card, content, flags=re.DOTALL)
            
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Updated {name}')

# Lists
forms = ["caregiverassignment.html", "changepassword.html", "dailyactivitylog.html", "doctorappointment.html", "elderprofile.html", "emergencycontact.html", "feedback.html", "forgotpassword.html", "healthalert.html", "healthvitalrecord.html", "login.html", "medication.html", "medicationreminder.html", "userlogin.html", "userreg.html"]
views = ["viewcaregiverassignment.html", "viewdailyactivitylog.html", "viewdoctorappointmentc.html", "viewelderprofile.html", "viewemergencycontact.html", "viewfeedback.html", "viewhealthalert.html", "viewhealthvitalrecord.html", "viewmedication.html", "viewmedicationreminder.html", "viewuserlogin.html", "viewuserregistration.html"]

for f in forms: process_file(f, is_view=False)
for v in views: process_file(v, is_view=True)
