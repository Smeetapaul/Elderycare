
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
  padding: 120px 20px 40px;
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
h2 { margin-bottom: 30px; font-weight: 600; letter-spacing: 1px; color: #fff; text-shadow: 0 2px 4px rgba(0,0,0,0.3); font-size: 24px; }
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

.nav { position: fixed; top: 0; left: 0; width: 100%; z-index: 1000; }
</style>
'''

page_titles = {
    "caregiverassignment.html": "Assign Caregiver",
    "changepassword.html": "Change Password",
    "dailyactivitylog.html": "Daily Activity Log",
    "doctorappointment.html": "Schedule Appointment",
    "elderprofile.html": "Elder Profile Setup",
    "emergencycontact.html": "Emergency Contacts",
    "feedback.html": "Submit Feedback",
    "forgotpassword.html": "Reset Password",
    "healthalert.html": "Emergency Health Alert",
    "healthvitalrecord.html": "Add Health Record",
    "login.html": "System Login",
    "medication.html": "Medication Schedule",
    "medicationreminder.html": "Set Reminder",
    "userlogin.html": "User Login",
    "userreg.html": "Health Registration",
    "viewcaregiverassignment.html": "Caregiver Assignments",
    "viewdailyactivitylog.html": "Daily Activity Logs",
    "viewdoctorappointmentc.html": "Doctor Appointments",
    "viewelderprofile.html": "Elder Profiles",
    "viewemergencycontact.html": "Emergency Contacts List",
    "viewfeedback.html": "User Feedback Records",
    "viewhealthalert.html": "Health Alert History",
    "viewhealthvitalrecord.html": "Vital Sign Records",
    "viewmedication.html": "Medication Schedules",
    "viewmedicationreminder.html": "Medication Reminders",
    "viewuserlogin.html": "User Login History",
    "viewuserregistration.html": "System Registrations",
}

field_map = {
    "caregiverassignment.html": [('Elder Name', 't1'), ('Caregiver', 't2'), ('Date', 't3'), ('Notes', 't4'), ('Status', 't5')],
    "changepassword.html": [('Old Password', 't1', 'password'), ('New Password', 't2', 'password'), ('Confirm Password', 't3', 'password')],
    "dailyactivitylog.html": [('Elder Name', 't1'), ('Date', 't2'), ('Time', 't3'), ('Activity', 't4'), ('Notes', 't5')],
    "doctorappointment.html": [('Elder Name', 't1'), ('Doctor', 't2'), ('Date', 't3'), ('Time', 't4'), ('Purpose', 't5'), ('Hospital', 't6'), ('Status', 't7'), ('Prescription', 't8')],
    "elderprofile.html": [('User', 't1'), ('DOB', 't2'), ('Gender', 't3'), ('Blood Group', 't4'), ('Height', 't5'), ('Weight', 't6'), ('Emergency Contact Name', 't7'), ('Emergency Contact Number', 't8'), ('Medical Conditions', 't9'), ('Photo', 't10', 'file')],
    "emergencycontact.html": [('Elder Name', 't1'), ('Contact Name', 't2'), ('Relationship', 't3'), ('Phone Number', 't4'), ('Alt Number', 't5')],
    "feedback.html": [('User', 't1'), ('Date', 't2'), ('Comment', 't3'), ('Rating', 't4')],
    "forgotpassword.html": [('Email', 't1')],
    "healthalert.html": [('Elder Name', 't1'), ('Alert Type', 't2'), ('Date', 't3'), ('Time', 't4'), ('Severity', 't5'), ('Description', 't6'), ('Action Taken', 't7'), ('Status', 't8')],
    "healthvitalrecord.html": [('Elder Name', 't1'), ('Date', 't2'), ('Time', 't3'), ('BP', 't4'), ('Heart Rate', 't5'), ('Temp', 't6'), ('SPO2', 't7'), ('Weight', 't8'), ('Glucose', 't9'), ('Notes', 't10')],
    "login.html": [('Username', 't1'), ('Password', 't2', 'password')],
    "medication.html": [('Elder Name', 't1'), ('Medication Name', 't2'), ('Dosage', 't3'), ('Frequency', 't4'), ('Start Date', 't5'), ('End Date', 't6'), ('Instructions', 't7')],
    "medicationreminder.html": [('Medication', 't1'), ('Reminder Time', 't2'), ('Is Taken', 't3')],
    "userlogin.html": [('Username', 't1'), ('Password', 't2', 'password')],
    "userreg.html": [('Elder Name', 't1'), ('Alert Type', 't2'), ('Date', 't3'), ('Time', 't4'), ('Severity', 't5'), ('Description', 't6'), ('Action Taken', 't7'), ('Status', 't8')],
}

menus = {
    "caretaker": ["viewelderprofile.html", "viewhealthvitalrecord.html", "medication.html", "medicationreminder.html", "viewdoctorappointmentc.html", "healthalert.html", "dailyactivitylog.html", "emergencycontact.html", "viewcaregiverassignment.html", "viewfeedback.html"],
    "user": ["elderprofile.html", "healthvitalrecord.html", "viewmedication.html", "viewmedicationreminder.html", "doctorappointment.html", "viewhealthalert.html", "viewdailyactivitylog.html", "viewemergencycontact.html", "caregiverassignment.html", "feedback.html"],
    "guest": ["registration.html", "login.html", "userlogin.html", "userreg.html", "forgotpassword.html", "changepassword.html", "viewuserregistration.html", "viewuserlogin.html"]
}

def get_menu(name):
    for role, files in menus.items():
        if name in files: return f"{role}_menu.html"
    return "guest_menu.html"

def modernize_form(name):
    path = os.path.join('user/templates', name)
    if not os.path.exists(path): return
    
    fields = field_map.get(name, [])
    menu_file = get_menu(name)
    title = page_titles.get(name, "CareNest")
    
    fields_html = '{% csrf_token %}\n'
    for f in fields:
        label = f[0]
        fname = f[1]
        ftype = f[2] if len(f) > 2 else 'text'
        fields_html += f'<div class="input-box"><label>{label}</label><input type="{ftype}" name="{fname}"></div>\n'
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>CareNest - {title}</title>
    {style}
</head>
<body>
<div class="nav">
    {{% include '{menu_file}' %}}
</div>
<div class="card">
    <h2>{title}</h2>
    <form method="post" {"enctype='multipart/form-data'" if any(f[2] == 'file' for f in fields if len(f)>2) else ""}>
        {fields_html}
        <button type="submit">Submit Details</button>
    </form>
</div>
</body>
</html>
'''
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'Modernized Form: {name}')

def modernize_view(name):
    path = os.path.join('user/templates', name)
    if not os.path.exists(path): return
    
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    table_match = re.search(r'(<table.*?>.*?</table>)', content, flags=re.DOTALL)
    if not table_match: return
    
    table_html = table_match.group(1).replace('border="2"', '').replace('border="1"', '')
    menu_file = get_menu(name)
    title = page_titles.get(name, "CareNest Data View")
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>CareNest - {title}</title>
    {style}
</head>
<body>
<div class="nav">
    {{% include '{menu_file}' %}}
</div>
<div class="card card-wide">
    <h2>{title}</h2>
    <div style="overflow-x:auto;">
        {table_html}
    </div>
</div>
</body>
</html>
'''
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'Modernized View: {name}')

# Execution
for f in field_map.keys(): modernize_form(f)
views = ["viewcaregiverassignment.html", "viewdailyactivitylog.html", "viewdoctorappointmentc.html", "viewelderprofile.html", "viewemergencycontact.html", "viewfeedback.html", "viewhealthalert.html", "viewhealthvitalrecord.html", "viewmedication.html", "viewmedicationreminder.html", "viewuserlogin.html", "viewuserregistration.html"]
for v in views: modernize_view(v)
