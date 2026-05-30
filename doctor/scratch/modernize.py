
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
  padding: 80px 20px 30px;
  background: url('https://images.unsplash.com/photo-1588776814546-ec7e9c5c68a0?auto=format&fit=crop&w=1600&q=80') no-repeat center/cover fixed;
  position: relative;
}
body::before { content: ''; position: absolute; inset: 0; background: linear-gradient(rgba(30,40,80,0.75), rgba(120,60,120,0.65)); }
.card {
  position: relative;
  width: 100%;
  max-width: 450px;
  padding: 45px 30px;
  border-radius: 20px;
  background: rgba(255,255,255,0.12);
  backdrop-filter: blur(25px);
  border: 1px solid rgba(255,255,255,0.2);
  box-shadow: 0 15px 50px rgba(0,0,0,0.5);
  text-align: center;
  z-index: 1;
  color: #fff;
}
h2 { margin-bottom: 25px; font-weight: 600; }
.input-box { position: relative; margin-bottom: 16px; text-align: left; }
.input-box label { display: block; margin-bottom: 5px; font-size: 12px; color: #eee; }
.input-box input, .input-box select {
  width: 100%; padding: 12px 15px; border: none; border-radius: 10px; outline: none;
  background: rgba(255,255,255,0.18); color: #fff; font-size: 14px;
}
button {
  width: 100%; padding: 13px; border: none; border-radius: 10px;
  background: linear-gradient(135deg,#ff758c,#ff7eb3); color: white;
  cursor: pointer; font-size: 15px; font-weight: 500; transition: 0.3s; margin-top: 10px;
}
button:hover { transform: translateY(-3px); box-shadow: 0 10px 25px rgba(255,0,100,0.4); }
</style>
'''

files = ["caregiverassignment.html", "changepassword.html", "dailyactivitylog.html", "doctorappointment.html", "elderprofile.html", "emergencycontact.html", "feedback.html", "forgotpassword.html", "healthalert.html", "healthvitalrecord.html", "login.html", "medication.html", "medicationreminder.html", "userlogin.html", "userreg.html"]

for name in files:
    path = os.path.join('user/templates', name)
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace head
        content = re.sub(r'<head>.*?</head>', f'<head>\n    <meta charset="UTF-8">\n    <title>CareNest - {name}</title>\n    {style}\n</head>', content, flags=re.DOTALL)
        
        # Wrap form
        match = re.search(r'<form method="post">(.*?)</form>', content, flags=re.DOTALL)
        if match:
            form_content = match.group(1)
            # Clean up form content - convert plain text to labels
            lines = form_content.split('<br>')
            new_form_content = '{% csrf_token %}\n'
            for line in lines:
                line = line.strip()
                if not line or '{% csrf_token %}' in line: continue
                if '<input' in line:
                    parts = line.split('<input')
                    label = parts[0].strip().title()
                    if not label: label = "Field"
                    input_tag = '<input' + parts[1]
                    new_form_content += f'<div class="input-box"><label>{label}</label>{input_tag}</div>\n'
                elif '<select' in line:
                    parts = line.split('<select')
                    label = parts[0].strip().title()
                    if not label: label = "Selection"
                    select_tag = '<select' + parts[1]
                    new_form_content += f'<div class="input-box"><label>{label}</label>{select_tag}</div>\n'
            
            new_card = f'<div class="card"><h2>CareNest - {name.replace(".html", "").title()}</h2><form method="post">{new_form_content}<button type="submit">Submit</button></form></div>'
            content = re.sub(r'<form method="post">.*?</form>', new_card, content, flags=re.DOTALL)
        
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'Updated {name}')
