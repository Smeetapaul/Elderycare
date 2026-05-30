from django.shortcuts import redirect
from django.urls.base import reverse
from django.shortcuts import render

from user.models import elderprofile, userregistration, userlogin

from user.models import caregiverassignment

from user.models import healthvitalrecord

from user.models import medication

from user.models import medicationreminder

from user.models import doctorappointment, healthalert, dailyactivitylog, emergencycontact, feedback
import smtplib
import os

# Create your views here



def logcheck(request):
    if request.method=="POST":
        username=request.POST.get('t1')
        password = request.POST.get('t2')
        count=userlogin.objects.filter(username=username).count()
        if count>=1:
            udata=userlogin.objects.get(username=username)
            request.session['username'] = username
            request.session['type'] = udata.type
            upass=udata.password
            utype=udata.type
            if upass==password:
                if utype=='caretaker':
                    return render(request,'caretaker_home.html', {'alert_msg': 'Login successful!'})
                if utype=='user':
                    return render(request,'user_home.html', {'alert_msg': 'Login successful!'})


            else:
                return render(request,'userlogin.html',{'msg':'invalid password'})
        else:
            return render(request, 'userlogin.html', {'msg': 'invalid username'})

    return render(request,'userlogin.html')

def showcaretakerdashboard(request):
    return render(request, 'caretaker_home.html')

def showuserdashboard(request):
    return render(request, 'user_home.html')




def changepassword(request):
    uname=request.session['username']
    if request.method == 'POST':
        currentpass = request.POST.get('t1', '')
        newpass = request.POST.get('t2', '')
        confirmpass = request.POST.get('t3', '')

        ucheck = userlogin.objects.filter(username=uname).values()
        for a in ucheck:
            u = a['username']
            p = a['password']
            if u == uname and currentpass == p:
                if newpass == confirmpass:
                    userlogin.objects.filter(username=uname).update(password=newpass)
                    base_url=reverse('logcheck')
                    msg='password has been changed successfully'
                    return redirect(base_url,msg=msg)
                else:
                    return render(request, 'changepassword.html',{'msg': 'both the usename and password are incorrect'})
            else:
                return render(request, 'changepassword.html',{'msg': 'invalid username'})
    return render(request, 'changepassword.html')

def insertuserregistration(request):
    if request.method == 'POST':
        s1=request.POST.get("name")
        s2=request.POST.get("email")
        s3=request.POST.get("password")
        s4=request.POST.get("contact")
        s5=request.POST.get("city")
        s6=request.POST.get("address")
        s7=request.POST.get("role")
        userregistration.objects.create(name=s1,email=s2,password=s3,contact=s4,city=s5,address=s6,role=s7)
        userlogin.objects.create(username=s2,password=s3,type=s7)
        return render(request, "registration.html", {'alert_msg': 'Registration successful!'})
    return render(request, "registration.html")
def showuserregistration(request):
    userdict=userregistration.objects.all()
    return render(request,"viewuserregistration.html",{"userdict":userdict})
def deluserregistration(request,pk):
    id = userregistration.objects.get(id=pk)
    id.delete()
    userdict = userregistration.objects.all()
    return render(request, "viewuserregistration.html", {"userdict": userdict})

def forgotpassword(request):
    if request.method=="POST":
        uname = request.POST.get('t1', '')
        user = userlogin.objects.filter(username=uname).count()
        if user >= 1:
            userlog = userlogin.objects.filter(username=uname).values()
            for u in userlog:
                upass= u['password']
                content = upass
                mail = smtplib.SMTP('smtp.gmail.com', 587)
                mail.ehlo()
                mail.starttls()
                mail.login('smithapannakar01@gmail.com', 'gtha abff jmkd ihae')
                mail.sendmail('smithapannakar01@gmail', uname , content)
                mail.close()
                return render(request,'login.html', {'msg': 'Your password has been sent to your E-mail'})
        else:
            return render(request,'forgotpassword.html', {'msg': 'Enter a valid username'})
    return render(request,'forgotpassword.html')
def insertuserlogin(request):
    if request.method == 'POST':
        s1=request.POST.get("t1")
        s2=request.POST.get("t2")
        s3=request.POST.get("t3")
        userlogin.objects.create(username=s1,password=s2,type=s3)
        return render(request, "userlogin.html")
    return render(request, "userlogin.html")
def showuserlogin(request):
    userdict=userlogin.objects.all()
    return render(request,"viewuserlogin.html",{"userdict":userdict})
def deluserlogin(request,pk):
    id = userlogin.objects.get(id=pk)
    id.delete()
    userdict = userlogin.objects.all()
    return render(request, "viewuserlogin.html", {"userdict": userdict})


def insertelderprofile(request):
    if request.method == 'POST':
        s1=request.POST.get("t1")
        s2=request.POST.get("t2")
        s3=request.POST.get("t3")
        s4=request.POST.get("t4")
        s5=request.POST.get("t5")
        s6=request.POST.get("t6")
        s7=request.POST.get("t7")
        s8 = request.POST.get("t8")
        s9 = request.POST.get("t9")
        s10 = request.FILES.get("t10")

        # Validation
        if s10:
            if s10.size > 5 * 1024 * 1024:
                return render(request, "elderprofile.html", {'msg': 'File size too large (max 5MB)'})
            
            ext = os.path.splitext(s10.name)[1].lower()
            if ext not in ['.jpg', '.jpeg', '.png', '.gif']:
                return render(request, "elderprofile.html", {'msg': 'Invalid file type. Only JPG, PNG, GIF are allowed.'})

        elderprofile.objects.create(user=s1,date_of_birth=s2,gender=s3,blood_group =s4,height =s5,weight =s6,emergency_contact_name=s7,emergency_contact_number =s8,medical_conditions=s9,photo=s10)
        return render(request, "elderprofile.html", {'msg': 'Elder profile saved successfully'})
    return render(request, "elderprofile.html")
def showelderprofile(request):
    userdict=elderprofile.objects.all()
    return render(request,"viewelderprofile.html",{"userdict":userdict})
def delelderprofile(request,pk):
    id = elderprofile.objects.get(id=pk)
    id.delete()
    userdict = elderprofile.objects.all()
    return render(request, "viewelderprofile.html", {"userdict": userdict})


def insertcaregiverassignment(request):
    if request.method == 'POST':
        s1=request.POST.get("t1")
        s2=request.POST.get("t2")
        s3=request.POST.get("t3")
        s4=request.POST.get("t4")
        s5=request.POST.get("t5")
        s6=request.POST.get("t6")
        caregiverassignment.objects.create(elder=s1,caregiver=s2,assigned_date=s3,shift_timing =s4,responsibilities =s5,status =s6)
        return render(request, "caregiverassignment.html")
    return render(request, "caregiverassignment.html")
def showcaregiverassignment(request):
    userdict=caregiverassignment.objects.all()
    return render(request,"viewcaregiverassignment.html",{"userdict":userdict})
def delcaregiverassignment(request,pk):
    id = caregiverassignment.objects.get(id=pk)
    id.delete()
    userdict = caregiverassignment.objects.all()
    return render(request, "viewcaregiverassignment.html", {"userdict": userdict})


def inserthealthvitalrecord(request):
    if request.method == 'POST':
        s1=request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        s7 = request.POST.get("t7")
        s8 = request.POST.get("t8")
        s9 = request.POST.get("t9")
        s10 = request.POST.get("t10")
        healthvitalrecord.objects.create(elder=s1,recorded_by=s2,record_date=s3,blood_pressure =s4,heart_rate =s5,temperature =s6,oxygen_level=s7,blood_sugar =s8,weight=s9,remarks=s10)
        return render(request, "healthvitalrecord.html")
    return render(request, "healthvitalrecord.html")
def showhealthvitalrecord(request):
    userdict=healthvitalrecord.objects.all()
    return render(request,"viewhealthvitalrecord.html",{"userdict":userdict})
def delhealthvitalrecord(request,pk):
    id = healthvitalrecord.objects.get(id=pk)
    id.delete()
    userdict = healthvitalrecord.objects.all()
    return render(request, "viewhealthvitalrecord.html", {"userdict": userdict})


def insertmedication(request):
    if request.method == 'POST':
        s1=request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        s7 = request.POST.get("t7")
        s8 = request.POST.get("t8")
        s9 = request.POST.get("t9")
        medication.objects.create(elder=s1,prescribed_by=s2,medicine_name=s3,dosage =s4,frequency =s5,start_date =s6,end_date=s7,instructions =s8,status=s9)
        return render(request, "medication.html")
    return render(request, "medication.html")
def showmedication(request):
    userdict=medication.objects.all()
    return render(request,"viewmedication.html",{"userdict":userdict})
def delmedication(request,pk):
    id = medication.objects.get(id=pk)
    id.delete()
    userdict = medication.objects.all()
    return render(request, "viewmedication.html", {"userdict": userdict})


def insertmedicationreminder(request):
    if request.method == 'POST':
        s1=request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        medicationreminder.objects.create(medication=s1,elder=s2,reminder_time=s3,reminder_date =s4,taken_status =s5,noted_by =s6)
        return render(request, "medicationreminder.html")
    return render(request, "medicationreminder.html")
def showmedicationreminder(request):
    userdict=medicationreminder.objects.all()
    return render(request,"viewmedicationreminder.html",{"userdict":userdict})
def delmedicationreminder(request,pk):
    id = medicationreminder.objects.get(id=pk)
    id.delete()
    userdict = medicationreminder.objects.all()
    return render(request, "viewmedicationreminder.html", {"userdict": userdict})


def insertdoctorappointment(request):
    if request.method == 'POST':
        s1=request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        s7 = request.POST.get("t7")
        s8 = request.POST.get("t8")
        doctorappointment.objects.create(elder=s1,doctor=s2,appointment_date=s3,appointment_time =s4,purpose =s5,hospital_name =s6,status=s7,prescription =s8)
        return render(request, "doctorappointment.html")
    return render(request, "doctorappointment.html")
def showdoctorappointment(request):
    userdict=doctorappointment.objects.all()
    return render(request,"viewdoctorappointmentc.html",{"userdict":userdict})
def deldoctorappointment(request,pk):
    id = doctorappointment.objects.get(id=pk)
    id.delete()
    userdict = doctorappointment.objects.all()
    return render(request, "viewdoctorappointment.html", {"userdict": userdict})


def inserthealthalert(request):
    if request.method == 'POST':
        s1=request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        s7 = request.POST.get("t7")
        s8 = request.POST.get("t8")
        healthalert.objects.create(elder=s1,alert_type=s2,alert_date=s3,alert_time =s4,severity =s5,description =s6,action_taken=s7,resolved_status =s8)
        return render(request, "healthalert.html")
    return render(request, "healthalert.html")
def showhealthalert(request):
    userdict=healthalert.objects.all()
    return render(request,"viewhealthalert.html",{"userdict":userdict})
def delhealthalert(request,pk):
    id = healthalert.objects.get(id=pk)
    id.delete()
    userdict = healthalert.objects.all()
    return render(request, "viewhealthalert.html", {"userdict": userdict})


def insertdailyactivitylog(request):
    if request.method == 'POST':
        s1=request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        s7 = request.POST.get("t7")
        s8 = request.POST.get("t8")
        dailyactivitylog.objects.create(elder=s1,logged_by=s2,activity_date=s3,meal_status =s4,exercise_done =s5,sleep_hours =s6,mood=s7,notes =s8)
        return render(request, "dailyactivitylog.html")
    return render(request, "dailyactivitylog.html")

def showdailyactivitylog(request):
    userdict=dailyactivitylog.objects.all()
    return render(request,"viewdailyactivitylog.html",{"userdict":userdict})
def deldailyactivitylog(request,pk):
    id = dailyactivitylog.objects.get(id=pk)
    id.delete()
    userdict = dailyactivitylog.objects.all()
    return render(request, "viewdailyactivitylog.html", {"userdict": userdict})


def insertemergencycontact(request):
    if request.method == 'POST':
        s1=request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        s7 = request.POST.get("t7")
        s8 = request.POST.get("t8")
        emergencycontact.objects.create(elder=s1,contact_name=s2,relationship=s3,phone_number =s4,alternate_phone =s5,email =s6,address=s7,priority =s8)
        return render(request, "emergencycontact.html")
    return render(request, "emergencycontact.html")
def showemergencycontact(request):
    userdict=emergencycontact.objects.all()
    return render(request,"viewemergencycontact.html",{"userdict":userdict})
def delemergencycontact(request,pk):
    id = emergencycontact.objects.get(id=pk)
    id.delete()
    userdict = emergencycontact.objects.all()
    return render(request, "viewemergencycontact.html", {"userdict": userdict})


def insertfeedback(request):
    if request.method == 'POST':
        s1=request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        s7 = request.POST.get("t7")
        s8 = request.POST.get("t8")
        feedback.objects.create(user=s1,elder=s2,subject=s3,message =s4,rating =s5,feedback_date =s6,response=s7,response_date =s8)
        return render(request, "feedback.html")
    return render(request, "feedback.html")

def showfeedback(request):
    userdict=feedback.objects.all()
    return render(request,"viewfeedback.html",{"userdict":userdict})
def delfeedback(request,pk):
    id = feedback.objects.get(id=pk)
    id.delete()
    userdict = feedback.objects.all()
    return render(request, "viewfeedback.html", {"userdict": userdict})

def showindex(request):
    return render(request,"index.html")

def logout(request):
    request.session.flush()
    return redirect('showindex')














