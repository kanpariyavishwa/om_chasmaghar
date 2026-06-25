from django.shortcuts import render,redirect
from  django.http import HttpResponse
from django.core.files.storage import FileSystemStorage
from django.conf.urls.static import static
from django.core.mail import send_mail
from django.conf import settings
import mysql.connector as mcdb
from django.contrib import messages
conn=mcdb.connect(host="localhost",user="root",password="",database="optical")
print('successfull')
cur=conn.cursor()
from django.http import HttpResponse

def landingpage(request):
    return redirect('/user')


def mailsenddemo(request):
    subject='Django Mail Demo'
    message='Hello How  are   you?'
    email_from=settings.EMAIL_HOST_USER
    recipient_list=['prajapatiritu1507@gmail.com']
    send_mail(subject,message,email_from,recipient_list)
    return HttpResponse("Mail Sent")

def contactview(request):
    return render(request,'admin/contact.html')
def mailsendprocess(request):
    subject=request.POST['txt2']
    message=request.POST['txt3']
    recipient_list=[request.POST['txt1'],]
    email_from=settings.EMAIL_HOST_USER
    send_mail(subject,message,email_from,recipient_list)
    return HttpResponse("Mail Sent")
# Create your views here.
def adminpageview(request):
    return render(request,'admin.html')
def logpageview(request):
    return render(request,'admin/log.html')
def formbasicpageview(request):
    return render(request,'formbasic.html')
def regpageview(request):
    return render(request,'reg.html')
#dashboard
def mydashboardpageview(request):
    return  render(request,'admin/mydashboard.html')

def form5pageview(request):
    return render(request,'form5.html')
def form5pageprocess(request):
    txt1=request.POST["txt1"]
    txt2=request.POST["txt2"]
    txt3=request.POST["txt3"]
    cur.execute ("INSERT INTO student(st_id,st_name,st_gender)VALUES('{}','{}','{}')".format(txt1,txt2,txt3))
    conn.commit()
    return redirect(form5pageview)
def displaydata(request):
    cur.execute("SELECT * FROM student ")
    data = cur.fetchall()
    print(list(data))
    return render(request,'display.html',{'mydata' : data})
def deletedata(request):
    print("delete is",id)
    cur.execute("delete from student where st_id={}".format(id))
    conn.commit()
    return redirect(displaydata)
def editdata(request,id):
    print("edit id  is",id)
    cur.execute("select *  from student where st_id={}".format(id))
    data = cur.fetchone()
    print(list(data))
    return render(request,'edit.html',{'mydata':data})
def updatedata(request):
    if request.method == 'POST':
        print(request.POST)
        txt1=request.POST["txt1"]
        txt2=request.POST["txt2"]
        txt3=request.POST["txt3"]
        cur.execute("update student set st_name = '{}',st_gender='{}' where st_id='{}'".format(txt2,txt3,txt1))
        conn.commit()
        return redirect(displaydata)
    else:
         return redirect(displaydata)
def formbasicproud(request):
    return redirect(formbasicpageview)


#tables
def admin1pageview(request):
    return render(request,'admin1.html')
def admin1pageadmin0(request):
    return redirect(admin1pageview)
def employeepageview(request):
    return render(request,'employee.html')
def employeepageemployee1(request):
    return redirect(employeepageview)
def appointmentpageview(request):
    return render(request,'appointment.html')
def appointmentpageappointment1(request):
    return redirect(appointmentpageview)
def areapageview(request):
    return render(request,'area.html')
def areapagearea1(request):
    return redirect(areapageview)
def servicepageview(request):
    return render(request,'service.html')
def servicepageservice1(request):
    return redirect(servicepageview)
def brandpageview(request):
    return render(request,'brand.html')
def brandpagebrand1(request):
    return redirect(brandpageview)
def attendancepageview(request):
    return render(request,'attendance.html')
def attendancepageattendance1(request):
    return redirect(attendancepageview)
def customerpageview(request):
    return render(request,'customer.html')
def customerpagecustomer1(request):
    return redirect(customerpageview)
def categorypageview(request):
    return render(request,'category.html')
def categorypagecategory1(request):
    return redirect(categorypageview)
def productpageview(request):
    return render(request,'product.html')
def productpageproduct1(request):
    return redirect(productpageview)
def productimagepageview(request):
    return render(request,'productimage.html')
def productimagepageproduct1(request):
    return redirect(productimagepageview)
def paymentpageview(request):
    return render(request,'payment.html')
def paymentpagepayment1(request):
    return redirect(paymentpageview)
def orderpageview(request):
    return render(request,'order.html')
def orderpageorder1(request):
    return redirect(orderpageview)
def orderdetailpageview(request):
    return render(request,'orderdetail.html')
def orderdetailpageorderdetail1(request):
    return redirect(orderdetailpageview)
def shippingpageview(request):
    return render(request,'shipping.html')
def shippingpageshipping1(request):
    return redirect(shippingpageview)
def salarypageview(request):
    return render(request,'salary.html')
def salarypagesalary1(request):
    return redirect(salarypageview)
def feedbackpageview(request):
    return render(request,'feedback.html')
def feedbackpagefeedback1(request):
    return redirect(feedbackpageview)
#admin-login
def adminloginpageview(request):
   return render(request,'admin/admin-login.html')
def adminloginpage(request):
   return redirect(adminloginpageview)
def userhome(request):
   return render(request,'admin/userhome.html')



def userlogout(request):
    del request.session['user_email']
    del request.session['user_id']
    response=redirect(logpageview)
    response.delete_cookie('user_id')
    response.delete_cookie('user_email')
    return response

def loginpageprocess(request):
    uemail= request.POST['txt1']
    upassword=request.POST['txt2']
    cur.execute ("select * from tbl_admin where admin_email='{}' and admin_password='{}'".format(uemail,upassword))
    data = cur.fetchone()
    if data is not None:
        if len(data) > 0:
            user_db_id = data[0]
            user_db_email = data[2]
            request.session['user_id']=user_db_id
            request.session['user_email']=user_db_email
            response=redirect(userhome)
            response.set_cookie('user_id',user_db_id)
            response.set_cookie('user_email',user_db_email) 
            return response
        else:
            messages.success(request,'login failed!')
            return render(request,'admin/admin-login.html')
    messages.success(request,'login failed!')
    return render(request,'admin/admin-login.html')

def userhome(request):
    if 'user_email' in request.COOKIES and request.session.has_key('user_email'):
        admin_emails= request.session['user_email']
        admin_emailc=request.COOKIES['user_email']
        print("session email is"+admin_emails)
        print("cookie email is"+admin_emailc)
        return render(request,'admin/userhome.html')
    else:
        return redirect(adminloginpageview)
def changepasswordpageview(request):
   return render(request,'admin/changepassword.html')
def changepasswordpage(request):
   return redirect(changepasswordpageview)
def changepasswordprocess(request):
    print(request.session['user_id'])
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        user_id = request.session['user_id']
        opass=request.POST['opass']
        npass=request.POST['npass']
        cpass=request.POST['cpass']
        cur.execute("select * from tbl_admin where admin_id='{}'".format(user_id))
        db_data=cur.fetchone()
        if db_data is not None:
            if len(db_data) > 0:
                oldpassword_db= db_data[3]
                print(oldpassword_db)
                print(opass)
                if opass == oldpassword_db:
                    if npass!= cpass:
                        messages.success(request,'new and confirm password not matched')
                        return render(request,'admin/changepassword.html')
                    else:
                        cur.execute("update tbl_admin set admin_password={} where admin_id={}".format(npass,user_id))
                        conn.commit()
                        messages.success(request,'password change successfully')
                        return render(request,'admin/changepassword.html')
                else:
                    messages.success(request,'old password not matched')
                    return render(request,'admin/changepassword.html')
            else:
                redirect(adminloginpageview)
        else:
            messages.success(request,' not matched')
            redirect(adminloginpageview)
    else:
        redirect(adminloginpageview)

#password
def forgotpasswordpageview(request):
    return render(request,'admin/admin-forgot.html')
def forgotpageprocess(request):
    uemail=request.POST['txt1']
    print("aayu")
    cur.execute("select * from tbl_admin where admin_email='{}'".format(uemail))
    data=cur.fetchone()
    if data is not None:
        if len(data) > 0:
            user_db_password=data[3]
            subject='forgotpassword'
            message="hi password is"+user_db_password+"do Login"
            email_from=settings.EMAIL_HOST_USER
            recipient_list=[uemail]
            send_mail(subject,message,email_from,recipient_list)
            messages.success(request,'mail sent')
        else:
            return render(request,'admin/admin-login.html')
    return render(request,'admin/admin-forgot.html')

#add-admin
def addadminpageview(request): 
    return render(request,'admin/add-admin.html')
#add-data
def addadminprocess(request):
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    cur.execute ("INSERT INTO tbl_admin(admin_name,admin_email,admin_password,admin_mobileno)VALUES('{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4))
    conn.commit()
    messages.success(request,'Record data successfully!')
    return redirect(addadminpageview)
#display-admin
def displayadmin(request):
    return render(request,'admin/display-admin.html')
def displayadmin(request):
    cur.execute("SELECT * FROM tbl_admin ")
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-admin.html',{'mydata' : data})
#edit
def editadmin(request,id):
    cur.execute("SELECT * FROM tbl_admin where admin_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-admin.html',{'mydata' : data})
#update
def updateadminprocess(request,id):
    id = id
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    cur.execute ("update  tbl_admin set admin_name = '{}' ,admin_email = '{}',admin_password = '{}',admin_mobileno = '{}' where admin_id = '{}'".format(txt1,txt2,txt3,txt4,id))
    conn.commit()
    messages.success(request,'Record Updated successfully!')
    return redirect(displayadmin)
#delete
def deleteadmin(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_admin where admin_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displayadmin)


#add-appointment
def addappointmentpageview(request):
    cur.execute("select * from tbl_customer")
    cdata=cur.fetchall()
    cur.execute("select * from tbl_employee")
    edata=cur.fetchall()
    cur.execute("select * from tbl_area")
    adata=cur.fetchall()
    cur.execute("select * from tbl_service")
    sdata=cur.fetchall()
    return render(request,'admin/add-appointment.html',{'cdata':cdata,'edata':edata,'adata':adata,'sdata':sdata})
#add-data
def addappointmentprocess(request):
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    txt5 =request.POST['txt5']
    txt6 =request.POST['txt6']
    txt7 =request.POST['txt7']
    txt8 =request.POST['txt8']
    cur.execute ("INSERT INTO tbl_appointment(customer_id,appointment_date,appointment_status,service_id,employee_id,lefteye_detail,righteye_detail,area_id)VALUES('{}','{}','{}','{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7,txt8))
    conn.commit()
    messages.success(request,'Record data successfully!')
    return redirect(addappointmentpageview)
#display-appointment
def displayappointment(request):
    return render(request,'admin/display-appointment.html')
def displayappointment(request):
    cur.execute('''SELECT 
tbl_appointment.appointment_id,
tbl_customer.customer_name,
tbl_appointment.appointment_date,
tbl_appointment.appointment_status,
tbl_service.service_name,
tbl_employee.employee_name,
tbl_appointment.lefteye_detail,
tbl_appointment.righteye_detail,
tbl_area.area_name
FROM tbl_appointment
INNER JOIN tbl_customer
ON tbl_appointment.customer_id = tbl_customer.customer_id
INNER JOIN tbl_area
ON tbl_appointment.area_id = tbl_area.area_id
INNER JOIN tbl_employee
ON tbl_appointment.employee_id = tbl_employee.employee_id
INNER JOIN  tbl_service
ON tbl_appointment.service_id = tbl_service.service_id''')
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-appointment.html',{'mydata' : data})
#delete
def deleteappointment(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_appointment where appointment_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displayappointment)
#edit
def editappointmentpageview(request,id):
    cur.execute("select * from tbl_customer ")
    cdata=cur.fetchall()
    cur.execute("select * from tbl_employee ")
    edata=cur.fetchall()
    cur.execute("select * from tbl_area ")
    adata=cur.fetchall()
    cur.execute("select * from tbl_service ")
    sdata=cur.fetchall()
    cur.execute("SELECT * FROM tbl_appointment ")
    data = cur.fetchone()
    return render(request,'admin/edit-appointment.html',{'cdata':cdata,'edata':edata,'adata':adata,'sdata':sdata,'mydata' : data})        
#update
def updateappointmentprocess(request,id):
    id=id
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    txt5 =request.POST['txt5']
    txt6 =request.POST['txt6']
    txt7 =request.POST['txt7']
    txt8 =request.POST['txt8']
    cur.execute ("update tbl_appointment set customer_id='{}',appointment_date='{}',appointment_status='{}',service_id='{}',employee_id='{}',lefteye_detail='{}',righteye_detail='{}',area_id='{}' where appointment_id='{}'".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7,txt8,id))
    conn.commit()
    messages.success(request,'Record Updated successfully!')
    return redirect(displayappointment)

#add-area
def addareapageview(request):
    return render(request,'admin/add-area.html')
#add-data
def addareaprocess(request):
    txt1 =request.POST['txt1']
    cur.execute ("INSERT INTO tbl_area(area_name)VALUES('{}')".format(txt1))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addareapageview)
#display-area
def displayarea(request):
    return render(request,'admin/display-area.html')
def displayarea(request):
    cur.execute("SELECT * FROM tbl_area ")
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-area.html',{'mydata' : data})
#delete
def deletearea(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_area where area_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displayarea)
#edit
def editarea(request,id):
    cur.execute("SELECT * FROM tbl_area where area_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-area.html',{'mydata' : data})
#update
def updateareaprocess(request,id):
    id = id
    txt1 =request.POST['txt1']
    cur.execute ("update tbl_area set area_name='{}' where area_id='{}'".format(txt1,id))
    conn.commit()
    messages.success(request,'Record Updated successfully!')
    return redirect(displayarea)



#add-attendance
def addattendancepageview(request):
    cur.execute("select * from tbl_employee")
    edata=cur.fetchall()
    return render(request,'admin/add-attendance.html',{'edata':edata})
#add-data
def addattendanceprocess(request):
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    cur.execute ("INSERT INTO tbl_attendance(employee_id,attendance_date,attendance_present)VALUES('{}','{}','{}')".format(txt1,txt2,txt3))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addattendancepageview)
#display-attendance
def displayattendance(request):
    return render(request,'admin/display-attendance.html')
def displayattendance(request):
    cur.execute('''SELECT 
tbl_attendance.attendance_id,
tbl_employee.employee_name,
tbl_attendance.attendance_date,
tbl_attendance.attendance_present
FROM tbl_attendance
INNER JOIN tbl_employee
ON tbl_attendance.employee_id = tbl_employee.employee_id;''')
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-attendance.html',{'mydata' : data})
#delete
def deleteattendance(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_attendance where attendance_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displayattendance)
#edit
def editattendance(request,id):
    cur.execute("select * from tbl_employee where employee_id='{}'".format(id))
    edata=cur.fetchall()
    cur.execute("SELECT * FROM tbl_attendance where attendance_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-attendance.html',{'edata':edata,'mydata':data})
#update
def updateattendanceprocess(request,id):
    id=id
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    cur.execute ("update tbl_attendance set employee_id='{}',attendance_date='{}',attendance_present='{}' where attendance_id='{}' ".format(txt1,txt2,txt3,id))
    conn.commit()
    messages.success(request,'Record Updated successfully!')
    return redirect(displayattendance)

#add-brand
def addbrandpageview(request):
    return render(request,'admin/add-brand.html')
#add-data
def addbrandprocess(request):
    txt1 =request.POST['txt1'] 
    txt2 =request.FILES['txt2'] 
    fs= FileSystemStorage()
    myfileupload = fs.save(txt2.name,txt2)
    uploaded_file_url=fs.url(myfileupload)
    print("url:"+uploaded_file_url)  
    cur.execute ("INSERT INTO tbl_brand(brand_name,brand_image)VALUES('{}','{}')".format(txt1,txt2))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addbrandpageview)
#display-brand
def displaybrand(request):
    return render(request,'admin/display-brand.html')
def displaybrand(request):
    cur.execute("select * from tbl_brand")
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-brand.html',{'mydata' : data})
#delete
def deletebrand(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_brand where brand_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displaybrand)
#edit
def editbrand(request,id):
    cur.execute("SELECT * FROM tbl_brand where brand_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-brand.html',{'mydata' : data})
#update
def updatebrandprocess(request,id):
    id = id
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    cur.execute ("update tbl_brand set brand_name='{}',brand_image='{}' where brand_id='{}'".format(txt1,txt2,id))
    conn.commit()
    messages.success(request,'Record Updated successfully!')
    return redirect(displaybrand)



#add-category
def addcategorypageview(request):
    return render(request,'admin/add-category.html')
#add-data
def addcategoryprocess(request):
    txt1 =request.POST['txt1']    
    cur.execute ("INSERT INTO tbl_category(category_name)VALUES('{}')".format(txt1))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addcategorypageview)
#display-category
def displaycategory(request):
    return render(request,'admin/display-category.html')
def displaycategory(request):
    cur.execute("SELECT * FROM tbl_category ")
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-category.html',{'mydata' : data})
#delete
def deletecategory(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_category where category_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displaycategory)
#edit
def editcategory(request,id):
    cur.execute("SELECT * FROM tbl_category where  category_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-category.html',{'mydata' : data})
#update
def updatecategoryprocess(request,id):
    id=id
    txt1 =request.POST['txt1']    
    cur.execute ("update  tbl_category set category_name='{}' where category_id='{}'".format(txt1,id))
    conn.commit()
    messages.success(request,'Recorrd Updated successfully!')
    return redirect(displaycategory)

#add-customer
def addcustomerpageview(request):
    cur.execute("select * from tbl_area")
    adata=cur.fetchall()
    return render(request,'admin/add-customer.html',{'adata':adata})
#add-data
def addcustomerprocess(request):
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    txt5 =request.POST['txt5']
    txt6 =request.POST['txt6']
    txt7 =request.POST['txt7']
    cur.execute ("INSERT INTO tbl_customer(customer_name,customer_gender,customer_dob,customer_email,customer_password,customer_address,area_id)VALUES('{}','{}','{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addcustomerpageview)
#display-customer
def displaycustomer(request):
    return render(request,'admin/display-customer.html')
def displaycustomer(request):
    cur.execute('''SELECT 
tbl_customer.customer_id,
tbl_customer.customer_name,
tbl_customer.customer_gender,
tbl_customer.customer_dob,
tbl_customer.customer_email,
tbl_customer.customer_password,
tbl_customer.customer_address,
tbl_area.area_name
FROM tbl_customer
INNER JOIN tbl_area
ON tbl_customer.area_id = tbl_area.area_id''')
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-customer.html',{'mydata' : data})
#delete
def deletecustomer(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_customer where customer_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displaycustomer)
#edit
def editcustomer(request,id):
    cur.execute("select * from tbl_area where area_id='{}'".format(id))
    adata=cur.fetchall()
    cur.execute("SELECT * FROM tbl_customer where customer_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-customer.html',{'adata':adata,'mydata':data})
#update
def updatecustomerprocess(request,id):
    id=id
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    txt5 =request.POST['txt5']
    txt6 =request.POST['txt6']
    txt7 =request.POST['txt7']
    cur.execute ("update tbl_customer set customer_name='{}',customer_gender='{}',customer_dob='{}',customer_email='{}',customer_password='{}',customer_address='{}',area_id='{}' where customer_id='{}'".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7,id))
    conn.commit()
    messages.success(request,'Record Updated successfully!')
    return redirect(displaycustomer)


#add-employee
def addemployeepageview(request):
    cur.execute("select * from tbl_area")
    adata=cur.fetchall()
    return render(request,'admin/add-employee.html',{'adata':adata})
#add-data
def addemployeeprocess(request):
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    txt5 =request.POST['txt5']
    txt6 =request.POST['txt6']
    txt7 =request.POST['txt7']
    txt8 =request.POST['txt8']
    cur.execute ("INSERT INTO tbl_employee(employee_name,employee_gender,employee_email,employee_password,employee_mobileno,employee_address,area_id,emplloyee_doj)VALUES('{}','{}','{}','{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7,txt8))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addemployeepageview)
#display-employee
def displayemployee(request):
    return render(request,'admin/display-employee.html')
def displayemployee(request):
    cur.execute('''SELECT
tbl_employee.employee_id,
tbl_employee.employee_name,
tbl_employee.employee_gender,
tbl_employee.employee_email,
tbl_employee.employee_password,
tbl_employee.employee_mobileno,
tbl_employee.employee_address,
tbl_area.area_name,
tbl_employee.emplloyee_doj
FROM tbl_employee
INNER JOIN tbl_area
ON tbl_employee.area_id = tbl_area.area_id''')
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-employee.html',{'mydata' : data})
#delete
def deleteemployee(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_employee where employee_id={}".format(id))
    conn.commit()
    messages.success(request,'Record deleted successfully!')
    return redirect(displayemployee)
#edit
def editemployee(request,id):
    cur.execute("select * from tbl_area where area_id='{}'".format(id))
    adata=cur.fetchall()
    cur.execute("SELECT * FROM tbl_employee where employee_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-employee.html',{'adata':adata,'mydata':data})
#update
def updateemployeeprocess(request,id):
    id=id
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    txt5 =request.POST['txt5']
    txt6 =request.POST['txt6']
    txt7 =request.POST['txt7']
    txt8 =request.POST['txt8']
    cur.execute ("update  tbl_employee set employee_name='{}',employee_gender='{}',employee_email='{}',employee_password='{}',employee_mobileno='{}',employee_address='{}',area_id='{}',emplloyee_doj='{}' where employee_id={}".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7,txt8,id))
    conn.commit()
    messages.success(request,'Update Created successfully!')
    return redirect(displayemployee)

#add-feedback
def addfeedbackpageview(request):
    cur.execute("select * from tbl_customer")
    cdata=cur.fetchall()
    cur.execute("select * from tbl_product")
    pdata=cur.fetchall()
    return render(request,'admin/add-feedback.html',{'cdata':cdata,'pdata':pdata})
#add-data
def addfeedbackprocess(request):
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    cur.execute ("INSERT INTO tbl_feedback(customer_id,feedback_date,feedback_detail,product_id)VALUES('{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addfeedbackpageview)
#display-feedback
def displayfeedback(request):
    return render(request,'admin/display-feedback.html')
def displayfeedback(request):
    cur.execute('''SELECT
tbl_feedback.Feedback_id,
tbl_customer.customer_name,
tbl_feedback.Feedback_date,
tbl_feedback.Feedback_detail,
tbl_product.product_name
FROM tbl_feedback
INNER JOIN tbl_customer
ON tbl_feedback.customer_id = tbl_customer.customer_id
INNER JOIN tbl_product
ON tbl_feedback.product_id = tbl_product.product_id''')
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-feedback.html',{'mydata' : data})
#delete
def deletefeedback(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_feedback where feedback_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displayfeedback)
#edit
def editfeedback(request,id):
    cur.execute("select * from tbl_customer where customer_id={}".format(id))
    cdata=cur.fetchall()
    cur.execute("select * from tbl_product where product_id={}".format(id))
    pdata=cur.fetchall()
    cur.execute("SELECT * FROM tbl_feedback where feedback_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-feedback.html',{'cdata':cdata,'pdata':pdata,'mydata' : data})  
#update
def updatefeedbackprocess(request,id):
    id=id
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    cur.execute ("update tbl_feedback set customer_id='{}',feedback_date='{}',feedback_detail='{}',product_id='{}' where feedback_id={}".format(txt1,txt2,txt3,txt4,id))
    conn.commit()
    messages.success(request,'Record Updated successfully!')
    return redirect(displayfeedback)

#add-order
def addorderpageview(request):
    cur.execute("select * from tbl_customer")
    cdata=cur.fetchall()
    return render(request,'admin/add-order.html',{'cdata':cdata})
#add-data
def addorderprocess(request):
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    # txt4 =request.POST['txt4']
    cur.execute ("INSERT INTO tbl_order(ordermaster_date,ordermaster_status,customer_id)VALUES('{}','{}','{}')".format(txt1,txt2,txt3))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addorderpageview)
#display-order
def displayorder(request):
    return render(request,'admin/display-order.html')
def displayorder(request):
    cur.execute('''SELECT 
tbl_order.ordermaster_id,
tbl_order.ordermaster_date,
tbl_order.ordermaster_status,
tbl_customer.customer_name
FROM tbl_order
INNER JOIN tbl_customer
ON tbl_order.customer_id = tbl_customer.customer_id''')
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-order.html',{'mydata' : data})
#delete
def deleteorder(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_order where ordermaster_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displayorder)
#edit
def editorder(request,id):
    cur.execute("select * from tbl_customer where customer_id='{}'".format(id))
    cdata=cur.fetchall()
    cur.execute("SELECT * FROM tbl_order where ordermaster_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-order.html',{'cdata':cdata,'mydata':data})
#update
def updateorderprocess(request,id):
    id=id
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    # txt4 =request.POST['txt4']
    cur.execute ("update tbl_order set ordermaster_date='{}',ordermaster_status='{}',customer_id='{}' where ordermaster_id='{}'".format(txt1,txt2,txt3,id))
    conn.commit()
    messages.success(request,'Record updated successfully!')
    return redirect(displayorder)

#add-orderdetail
def addorderdetailpageview(request):
    cur.execute("select * from tbl_order")
    odata=cur.fetchall()
    cur.execute("select * from tbl_product")
    pdata=cur.fetchall()
    return render(request,'admin/add-orderdetail.html',{'odata':odata,'pdata':pdata})
#add-data
def addorderdetailprocess(request):
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    cur.execute ("INSERT INTO tbl_orderdetail(ordermaster_id,product_id,qty,price)VALUES('{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addorderdetailpageview)
#display-orderdetail
def displayorderdetail(request):
    return render(request,'admin/display-orderdetail.html')
def displayorderdetail(request):
    cur.execute('''SELECT 
tbl_orderdetail.orderdetail_id,
tbl_order.ordermaster_date,
tbl_product.product_name,
tbl_orderdetail.qty ,
tbl_orderdetail.price
FROM tbl_orderdetail
INNER JOIN tbl_order
ON tbl_orderdetail.ordermaster_id = tbl_order.ordermaster_id
INNER JOIN tbl_product
ON tbl_orderdetail.product_id = tbl_product.product_id''')
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-orderdetail.html',{'mydata' : data})
#delete
def deleteorderdetail(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_orderdetail where orderdetail_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displayorderdetail)
#edit
def editorderdetail(request,id):
    cur.execute("select * from tbl_order where ordermaster_id={}".format(id))
    odata=cur.fetchall()
    cur.execute("select * from tbl_product where product_id={}".format(id))
    pdata=cur.fetchall()
    cur.execute("SELECT * FROM tbl_orderdetail where orderdetail_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-orderdetail.html',{'odata':odata,'pdata':pdata,'mydata' : data})
#update
def updateorderdetailprocess(request,id):
    id=id
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    cur.execute ("update tbl_orderdetail set ordermaster_id='{}',product_id='{}',qty='{}',price='{}' where ordermaster_id='{}'".format(txt1,txt2,txt3,txt4,id))
    conn.commit()
    messages.success(request,'Update Record successfully!')
    return redirect(displayorderdetail)

#add-payment
def addpaymentpageview(request):
    cur.execute("select * from tbl_order")
    odata=cur.fetchall()
    return render(request,'admin/add-payment.html',{'odata':odata})
#add-data
def addpaymentprocess(request):
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']    
    cur.execute ("INSERT INTO tbl_payment(ordermaster_id,payment_amount,payment_method)VALUES('{}','{}','{}')".format(txt1,txt2,txt3))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addpaymentpageview)
#display-payment
def displaypayment(request):
    return render(request,'admin/display-payment.html')
def displaypayment(request):
    cur.execute('''SELECT
tbl_payment.payment_id,
tbl_order.ordermaster_date,
tbl_payment.payment_amount,
tbl_payment.payment_method
FROM tbl_payment
INNER JOIN tbl_order
ON tbl_payment.ordermaster_id = tbl_order.ordermaster_id''')
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-payment.html',{'mydata' : data})
#delete
def deletepayment(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_payment where payment_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displaypayment)
#edit
def editpayment(request,id):
    cur.execute("select * from tbl_order where ordermaster_id={}".format(id))
    odata=cur.fetchall()
    cur.execute("SELECT * FROM tbl_payment where payment_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-payment.html',{'odata':odata,'mydata' : data})
#update
def updatepaymentprocess(request,id):
    id=id
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']    
    cur.execute ("update tbl_payment set ordermaster_id='{}',payment_amount='{}',payment_method='{}' where payment_id='{}'".format(txt1,txt2,txt3,id))
    conn.commit()
    messages.success(request,'Update Record successfully!')
    return redirect(displaypayment)

#add-product
def addproductpageview(request):
    cur.execute("select * from tbl_subcategory")
    sdata=cur.fetchall()
    cur.execute("select * from tbl_brand")
    bdata=cur.fetchall()
    return render(request,'admin/add-product.html',{'sdata':sdata,'bdata':bdata})
#add-data
def addproductprocess(request):
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    txt5 =request.POST['txt5']
    txt6 =request.FILES['txt6']
    txt7 =request.POST['txt7']
    txt8 =request.POST['txt8']
    txt9 =request.POST['txt9']
    fs= FileSystemStorage()
    myfileupload = fs.save(txt6.name,txt6)
    uploaded_file_url=fs.url(myfileupload)
    print("url:"+uploaded_file_url)
    cur.execute ("INSERT INTO tbl_product(product_name,product_price,product_details,product_color,product_modelno,product_image,product_stock,subcategory_id,brand_id)VALUES('{}','{}','{}','{}','{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7,txt8,txt9))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addproductpageview)
#display-product
def displayproduct(request):
    return render(request,'admin/display-product.html')
def displayproduct(request):
    cur.execute('''SELECT
tbl_product.product_id,
tbl_product.product_name,
tbl_product.product_price,
tbl_product.product_details,
tbl_product.product_color,
tbl_product.product_modelno,
tbl_product.product_image,
tbl_product.product_stock,
tbl_subcategory.subcategory_name,
tbl_brand.brand_name
from tbl_product
INNER JOIN tbl_brand
ON tbl_product.brand_id = tbl_brand.brand_id
INNER JOIN tbl_subcategory
ON tbl_product.subcategory_id = tbl_subcategory.subcategory_id''')
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-product.html',{'mydata' : data})
#delete
def deleteproduct(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_product where product_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displayproduct)
#edit
def editproduct(request,id):
    cur.execute("select * from tbl_subcategory ".format(id))
    sdata=cur.fetchall()
    cur.execute("select * from tbl_brand ".format(id))
    bdata=cur.fetchall()
    cur.execute("SELECT * FROM tbl_product where product_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-product.html',{'sdata':sdata,'bdata':bdata,'mydata' : data})
#update
def updateproductprocess(request,id):
    id=id
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    txt5 =request.POST['txt5']
    txt6 =request.POST['txt6']
    txt7 =request.POST['txt7']
    txt8 =request.POST['txt8']
    txt9 =request.POST['txt9']
    cur.execute ("update tbl_product set product_name='{}',product_price='{}',product_details='{}',product_color='{}',product_modelno='{}',product_image='{}',product_stock='{}',subcategory_id='{}',brand_id='{}' where product_id='{}'".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7,txt8,txt9,id))
    conn.commit()
    messages.success(request,'Update Record successfully!')
    return redirect(displayproduct)

#add-productimage
def addproductimagepageview(request):
    cur.execute("select * from tbl_product")
    pdata=cur.fetchall()
    return render(request,'admin/add-productimage.html',{'pdata':pdata})
#add-data
def addproductimageprocess(request):
    txt1 =request.POST['txt1']
    txt2 =request.FILES['txt2']  
    fs= FileSystemStorage()
    myfileupload = fs.save(txt2.name,txt2)
    uploaded_file_url=fs.url(myfileupload)
    print("url:"+uploaded_file_url)
    cur.execute ("INSERT INTO tbl_product_image(product_id,product_imagepath)VALUES('{}','{}')".format(txt1,txt2))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addproductimagepageview)
#display-productimage
def displayproductimage(request):
    return render(request,'admin/display-productimage.html')
def displayproductimage(request):
    cur.execute('''SELECT
tbl_product_image.product_imageid,
tbl_product.product_name,
tbl_product_image.product_imagepath
FROM tbl_product_image
INNER JOIN tbl_product
ON tbl_product_image.product_id = tbl_product.product_id''')
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-productimage.html',{'mydata' : data})
#delete
def deleteproductimage(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_product_image where product_imageid={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displayproductimage)
#edit
def editproductimage(request,id):
    cur.execute("select * from tbl_product where product_id={}".format(id))
    pdata=cur.fetchall()
    cur.execute("SELECT * FROM tbl_product_image where product_imageid={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-productimage.html',{'pdata':pdata,'mydata' : data})
#update
def updateproductimageprocess(request,id):
    id=id
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']  
    cur.execute ("update tbl_product_image set product_id='{}',product_imagepath='{}' where product_imageid='{}'".format(txt1,txt2,id))
    conn.commit()
    messages.success(request,'Update recoded successfully!')
    return redirect(displayproductimage)

#add-salary
def addsalarypageview(request):
    cur.execute("select * from tbl_employee")
    edata=cur.fetchall()
    return render(request,'admin/add-salary.html',{'edata':edata})
#add-data
def addsalaryprocess(request):
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    cur.execute ("INSERT INTO tbl_salary(employee_id,salary_ammount,salary_month,salary_method)VALUES('{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addsalarypageview)
#display-salary
def displaysalary(request):
    return render(request,'admin/display-salary.html')
def displaysalary(request):
    cur.execute('''SELECT
tbl_salary.salary_id,
tbl_employee.employee_name,
tbl_salary.salary_ammount,
tbl_salary.salary_month,
tbl_salary.salary_method
FROM tbl_salary
INNER JOIN tbl_employee
ON tbl_salary.employee_id = tbl_employee.employee_id''')
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-salary.html',{'mydata' : data})
#delete
def deletesalary(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_salary where salary_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displaysalary)
#edit
def editsalary(request,id):
    cur.execute("select * from tbl_employee where employee_id={}".format(id))
    edata=cur.fetchall()
    cur.execute("SELECT * FROM tbl_salary where salary_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-salary.html',{'edata':edata,'mydata' : data})
#update
def updatesalaryprocess(request,id):
    id=id
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    cur.execute ("update tbl_salary set employee_id='{}',salary_ammount='{}',salary_month='{}',salary_method='{}' where salary_id='{}'".format(txt1,txt2,txt3,txt4,id))
    conn.commit()
    messages.success(request,'Update recoded successfully!')
    return redirect(displaysalary)

#add-shipping
def addshippingpageview(request):
    cur.execute("select * from tbl_order")
    odata=cur.fetchall()
    cur.execute("select * from tbl_employee")
    edata=cur.fetchall()
    return render(request,'admin/add-shipping.html',{'odata':odata,'edata':edata})
#add-data
def addshippingprocess(request):
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    txt5 =request.POST['txt5']
    cur.execute ("INSERT INTO tbl_shipping(ordermaster_id,employee_id,mobile,address,shipping_status)VALUES('{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4,txt5))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addshippingpageview)
#display-shipping
def displayshipping(request):
    return render(request,'admin/display-shipping.html')
def displayshipping(request):
    cur.execute('''SELECT
tbl_shipping.shipping_id,
tbl_order.ordermaster_date,
tbl_employee.employee_name,
tbl_shipping.mobile,
tbl_shipping.address,
tbl_shipping.shipping_status
FROM tbl_shipping
INNER JOIN tbl_order
ON tbl_shipping.ordermaster_id = tbl_order.ordermaster_id
INNER JOIN tbl_employee
ON tbl_shipping.employee_id = tbl_employee.employee_id''')
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-shipping.html',{'mydata' : data})
#delete
def deleteshipping(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_shipping where shipping_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displayshipping)
#edit
def editshipping(request,id):
    cur.execute("select * from tbl_order where ordermaster_id={}".format(id))
    odata=cur.fetchall()
    cur.execute("select * from tbl_employee where employee_id={}".format(id))
    edata=cur.fetchall()
    cur.execute("SELECT * FROM tbl_shipping where shipping_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-shipping.html',{'odata':odata,'edata':edata,'mydata' : data})
#update
def updateshippingprocess(request,id):
    id=id
    txt1 =request.POST['txt1']
    txt2 =request.POST['txt2']
    txt3 =request.POST['txt3']
    txt4 =request.POST['txt4']
    txt5 =request.POST['txt5']
    cur.execute ("update tbl_shipping set ordermaster_id='{}',employee_id='{}',mobile='{}',address='{}',shipping_status='{}' where shipping_id='{}'".format(txt1,txt2,txt3,txt4,txt5,id))
    conn.commit()
    messages.success(request,'Update Record successfully!')
    return redirect(displayshipping)

#add-subcategory
def addsubcategorypageview(request):
    cur.execute("select * from tbl_category")
    cdata=cur.fetchall()
    return render(request,'admin/add-subcategory.html',{'cdata':cdata})
#add-data
def addsubcategoryprocess(request):
    txt1 =request.POST['txt1'] 
    txt2 = request.POST['txt2']   
    cur.execute ("INSERT INTO tbl_subcategory(subcategory_name,category_id)VALUES('{}','{}')".format(txt1,txt2))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addsubcategorypageview)
#display-subcategory
def displaysubcategory(request):
    return render(request,'admin/display-subcategory.html')
def displaysubcategory(request):
    cur.execute('''SELECT
tbl_subcategory.subcategory_id,
tbl_subcategory.subcategory_name,
tbl_category.category_name
FROM tbl_subcategory
INNER JOIN tbl_category
ON tbl_subcategory.category_id = tbl_category.category_id''')
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-subcategory.html',{'mydata' : data})
#delete
def deletesubcategory(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_subcategory where subcategory_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displaysubcategory)
#edit
def editsubcategory(request,id):
    cur.execute("select * from tbl_category where category_id={}".format(id))
    cdata=cur.fetchall()
    cur.execute("SELECT * FROM tbl_subcategory where  subcategory_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-subcategory.html',{'cdata':cdata,'mydata' : data})
#update
def updatesubcategoryprocess(request,id):
    id=id
    txt1 =request.POST['txt1'] 
    txt2 =request.POST['txt2']    
    cur.execute ("update  tbl_subcategory set subcategory_name='{}',category_id ='{}' where subcategory_id='{}'".format(txt1,txt2,id))
    conn.commit()
    messages.success(request,'Recorrd Updated successfully!')
    return redirect(displaysubcategory)
#service
#add
def addservicepageview(request):
    return render(request,'admin/add-service.html')
#add-data
def addserviceprocess(request):
    txt1 =request.POST['txt1']
    cur.execute ("INSERT INTO tbl_service(service_name)VALUES('{}')".format(txt1))
    conn.commit()
    messages.success(request,'Account Created successfully!')
    return redirect(addservicepageview)
#display
def displayservice(request):
    return render(request,'admin/display-service.html')
def displayservice(request):
    cur.execute("SELECT * FROM tbl_service ")
    data = cur.fetchall()
    print(list(data))
    return render(request,'admin/display-service.html',{'mydata' : data})
#delete
def deleteservice(request,id):
    print("delete is",id)
    cur.execute("delete from tbl_service where service_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully!')
    return redirect(displayservice)
#edit
def editservice(request,id):
    cur.execute("SELECT * FROM tbl_service where service_id={}".format(id))
    data = cur.fetchone()
    return render(request,'admin/edit-service.html',{'mydata' : data})
#update
def updateserviceprocess(request,id):
    id = id
    txt1 =request.POST['txt1']
    cur.execute ("update tbl_service set service_name='{}' where service_id='{}'".format(txt1,id))
    conn.commit()
    messages.success(request,'Record Updated successfully!')
    return redirect(displayservice)



def reportproduct(request):
    cur.execute("SELECT * FROM tbl_subcategory")
    data = cur.fetchall()
    #return list(data)
    print(list(data))
    return render(request,'admin/report/productreport.html',{'mydata':data})

def reportproduct1(request):
    if request.method == 'POST':
        print(request.POST)
        id = request.POST['txt1']
        cur.execute("SELECT * FROM tbl_subcategory")
        data = cur.fetchall()
        cur.execute('''SELECT `tbl_product`.`product_id`
    , `tbl_product`.`product_name`
    , `tbl_product`.`product_details`
    , `tbl_product`.`product_price`
    , `tbl_subcategory`.`subcategory_name`
    , `tbl_brand`.`brand_name`
    , `tbl_product`.`product_image`
FROM
    `tbl_subcategory`
    INNER JOIN `tbl_product` 
        ON (`tbl_subcategory`.`subcategory_id` = `tbl_product`.`subcategory_id`)
    INNER JOIN `tbl_brand` 
        ON (`tbl_brand`.`brand_id` = `tbl_product`.`brand_id`) WHERE `tbl_subcategory`.`subcategory_id` = '{}' '''.format(id))

        data1 = cur.fetchall()
        return render(request,'admin/report/productreport.html',{'mydata':data,'mydata1':data1})
    else:
        return redirect(reportproduct)

def reportproductb1(request):
    cur.execute("SELECT * FROM tbl_brand")
    data = cur.fetchall()
    #return list(data)
    print(list(data))
    return render(request,'admin/report/productreport2.html',{'mydata':data})

def reportproductb2(request):
    if request.method == 'POST':
        print(request.POST)
        id = request.POST['txt1']
        cur.execute("SELECT * FROM tbl_brand")
        data = cur.fetchall()
        cur.execute('''SELECT
    `tbl_product`.`product_id`
    , `tbl_product`.`product_name`
    , `tbl_product`.`product_details`
    , `tbl_product`.`product_price`
    , `tbl_subcategory`.`subcategory_name`
    , `tbl_brand`.`brand_name`
    , `tbl_product`.`product_image`
FROM
    `tbl_subcategory`
    INNER JOIN `tbl_product` 
        ON (`tbl_subcategory`.`subcategory_id` = `tbl_product`.`subcategory_id`)
    INNER JOIN `tbl_brand` 
        ON (`tbl_brand`.`brand_id` = `tbl_product`.`brand_id`) WHERE `tbl_brand`.`brand_id` = '{}' '''.format(id))

        data1 = cur.fetchall()
        return render(request,'admin/report/productreport2.html',{'mydata':data,'mydata1':data1})
    else:
        return redirect(reportproductb1)
    
def reportorder(request):
    cur.execute("SELECT * FROM tbl_order")
    data = cur.fetchall()
    #return list(data)
    print(list(data))
    return render(request,'admin/report/orderreport.html',{'mydata':data})

def reportorder2(request):
    if request.method == 'POST':
        print(request.POST)
        sd = request.POST['txt1']
        ed = request.POST['txt2']
        cur.execute("SELECT * FROM tbl_order")
        data = cur.fetchall()
        cur.execute('''SELECT
    `tbl_order`.`ordermaster_id`
    , `tbl_order`.`ordermaster_date`
    , `tbl_order`.`ordermaster_status`
    , `tbl_customer`.`customer_name`

FROM
    `tbl_customer`
    INNER JOIN `tbl_order` 
        ON (`tbl_customer`.`customer_id` = `tbl_order`.`customer_id`) 
        WHERE ordermaster_date between '{}' and '{}' '''.format(sd,ed))

        data1 = cur.fetchall()
        return render(request,'admin/report/orderreport.html',{'mydata':data,'mydata1':data1})
    else:
        return redirect(reportorder)
    
def reportorder3(request):
    cur.execute("SELECT * FROM tbl_customer")
    data = cur.fetchall()
    #return list(data)
    print(list(data))
    return render(request,'admin/report/orderreport2.html',{'mydata':data})

def reportorder4(request):
    if request.method == 'POST':
        print(request.POST)
        uname = request.POST['txt1']
        cur.execute("SELECT * FROM tbl_customer")
        data = cur.fetchall()
        cur.execute('''SELECT
    `tbl_order`.`ordermaster_id`
    , `tbl_order`.`ordermaster_date`
    , `tbl_order`.`ordermaster_status`
    , `tbl_customer`.`customer_name`
   
FROM
    `tbl_customer`
    INNER JOIN `tbl_order` 
        ON (`tbl_customer`.`customer_id` = `tbl_order`.`customer_id`) WHERE `tbl_order`.`customer_id` =  '{}' '''.format(uname))

        data1 = cur.fetchall()
        return render(request,'admin/report/orderreport2.html',{'mydata':data,'mydata1':data1})
    else:
        return redirect(reportorder)
