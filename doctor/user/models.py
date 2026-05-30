from django.db import models

# Create your models here.


# 0. User Registration
class userregistration(models.Model):
    name = models.CharField(max_length=40)
    email = models.CharField(max_length=40)
    password = models.CharField(max_length=40)
    contact = models.CharField(max_length=20)
    city = models.CharField(max_length=30)
    address = models.CharField(max_length=100)
    role = models.CharField(max_length=20)  # caretaker / user

# 1. User Login
class userlogin(models.Model):
    username = models.CharField(max_length=40)
    password = models.CharField(max_length=20)
    type = models.CharField(max_length=20)

# 2. Elder Profile Table
class elderprofile(models.Model):
    user = models.CharField(max_length=50)
    date_of_birth = models.CharField(max_length=25)
    gender = models.CharField(max_length=10)
    blood_group = models.CharField(max_length=10)
    height = models.CharField(max_length=20)
    weight = models.CharField(max_length=20)
    emergency_contact_name = models.CharField(max_length=40)
    emergency_contact_number = models.CharField(max_length=20)
    medical_conditions = models.CharField(max_length=200)
    photo = models.FileField(upload_to='documents/', null=True, blank=True)

# 3. Caregiver Assignment Table
class caregiverassignment(models.Model):
    elder = models.CharField(max_length=50)
    caregiver = models.CharField(max_length=50)
    assigned_date = models.CharField(max_length=25)
    shift_timing = models.CharField(max_length=50)
    responsibilities = models.CharField(max_length=200)
    status = models.CharField(max_length=20)  # active / inactive / transferred

# 4. Health Vital Record Table
class healthvitalrecord(models.Model):
    elder = models.CharField(max_length=50)
    recorded_by = models.CharField(max_length=50)
    record_date = models.CharField(max_length=25)
    blood_pressure = models.CharField(max_length=20)
    heart_rate = models.CharField(max_length=20)
    temperature = models.CharField(max_length=20)
    oxygen_level = models.CharField(max_length=20)
    blood_sugar = models.CharField(max_length=20)
    weight = models.CharField(max_length=20)
    remarks = models.CharField(max_length=200)

# 5. Medication Table
class medication(models.Model):
    elder = models.CharField(max_length=50)
    prescribed_by = models.CharField(max_length=50)
    medicine_name = models.CharField(max_length=100)
    dosage = models.CharField(max_length=50)
    frequency = models.CharField(max_length=50)  # once_daily / twice_daily / thrice_daily
    start_date = models.CharField(max_length=25)
    end_date = models.CharField(max_length=25)
    instructions = models.CharField(max_length=200)
    status = models.CharField(max_length=20)  # active / completed / stopped

# 6. Medication Reminder Table
class medicationreminder(models.Model):
    medication = models.CharField(max_length=50)
    elder = models.CharField(max_length=50)
    reminder_time = models.CharField(max_length=25)
    reminder_date = models.CharField(max_length=25)
    taken_status = models.CharField(max_length=20)  # pending / taken / missed
    noted_by = models.CharField(max_length=100)

# 7. Doctor Appointment Table
class doctorappointment(models.Model):
    elder = models.CharField(max_length=50)
    doctor = models.CharField(max_length=50)
    appointment_date = models.CharField(max_length=25)
    appointment_time = models.CharField(max_length=25)
    purpose = models.CharField(max_length=200)
    hospital_name = models.CharField(max_length=100)
    status = models.CharField(max_length=20)  # scheduled / completed / cancelled
    prescription = models.CharField(max_length=200)

# 8. Health Alert Table
class healthalert(models.Model):
    elder = models.CharField(max_length=50)
    alert_type = models.CharField(max_length=50)  # fall_detected / abnormal_bp / low_oxygen / high_sugar
    alert_date = models.CharField(max_length=25)
    alert_time = models.CharField(max_length=25)
    severity = models.CharField(max_length=20)  # low / medium / high / critical
    description = models.CharField(max_length=200)
    action_taken = models.CharField(max_length=200)
    resolved_status = models.CharField(max_length=20)  # pending / resolved

# 9. Daily Activity Log Table
class dailyactivitylog(models.Model):
    elder = models.CharField(max_length=100)
    logged_by =models.CharField(max_length=100)
    activity_date = models.CharField(max_length=25)
    meal_status = models.CharField(max_length=50)  # breakfast / lunch / dinner / snacks
    exercise_done = models.CharField(max_length=100)
    sleep_hours = models.CharField(max_length=20)
    mood = models.CharField(max_length=30)  # happy / neutral / sad / anxious
    notes = models.CharField(max_length=200)

# 10. Emergency Contact Table
class emergencycontact(models.Model):
    elder =models.CharField(max_length=100)
    contact_name = models.CharField(max_length=40)
    relationship = models.CharField(max_length=30)
    phone_number = models.CharField(max_length=20)
    alternate_phone = models.CharField(max_length=20)
    email = models.CharField(max_length=40)
    address = models.CharField(max_length=100)
    priority = models.CharField(max_length=10)  # 1 / 2 / 3

# 11. Feedback Table
class feedback(models.Model):
    user = models.CharField(max_length=100)
    elder = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    message = models.CharField(max_length=200)
    rating = models.CharField(max_length=10)
    feedback_date = models.CharField(max_length=25)
    response = models.CharField(max_length=200)
    response_date = models.CharField(max_length=25)
