from django.shortcuts import render,redirect
from  django.http import HttpResponse
from django.core.files.storage import FileSystemStorage
from django.conf.urls.static import static
import datetime
from django.core.mail import send_mail
from django.conf import settings
import mysql.connector as mcdb
from django.contrib import messages
conn=mcdb.connect(host="localhost",user="root",password="",database="optical")
print('successfull')
cur=conn.cursor()
from django.http import HttpResponse

def userlandingpage(request):
    return redirect(homepageview)
# Create your views here.


def loginpageview(request):
    return render(request,'user/login.html')
def signuppageview(request):
    cur.execute("select * from tbl_area")
    adata=cur.fetchall()
    return render(request,'user/signup.html',{'adata':adata})


def shoppageview(request):
    cur.execute("select * from tbl_product")
    mydata=cur.fetchall()
    cur.execute("SELECT     * from tbl_subcategory")
    data1 = cur.fetchall()
    #return list(data)
    print(list(data1))
    cur.execute("SELECT     * from tbl_brand")
    data2 = cur.fetchall()
    #return list(data)
    print(list(data2))
    return render(request,'user/shop.html',{'mydata':mydata,'catdata': data1,'bdata':data2})

def productlistingbycategory(request,id):
    print(id)
    cur.execute("""
    select * from `tbl_product` where `subcategory_id`  = '{}'
      """.format(id))
    data = cur.fetchall()
    #return list(data)
    print(list(data))
    cur.execute("SELECT     * from tbl_subcategory")
    data1 = cur.fetchall()
    #return list(data)
    print(list(data1))
    cur.execute("SELECT     * from tbl_brand")
    data2 = cur.fetchall()
    #return list(data)
    print(list(data2))
    return render(request, 'user/shop.html', {'mydata': data,'catdata': data1,'bdata':data2})


def productlistingbybrand(request,id):
    print(id)
    cur.execute("""
    select * from `tbl_product` where `brand_id`  = '{}'
      """.format(id))
    data = cur.fetchall()
    #return list(data)
    print(list(data))
    cur.execute("SELECT     * from tbl_subcategory")
    data1 = cur.fetchall()
    #return list(data)
    print(list(data1))
    cur.execute("SELECT     * from tbl_brand")
    data2 = cur.fetchall()
    #return list(data)
    print(list(data2))
    return render(request, 'user/shop.html', {'mydata': data,'catdata': data1,'bdata':data2})

def productsearch(request):
    search = request.GET['q']
    cur.execute("""
    select * from `tbl_product` where `product_name`  like '%{}%'
      """.format(search))
    data = cur.fetchall()
    #return list(data)
    print(list(data))
    cur.execute("SELECT     * from tbl_subcategory")
    data1 = cur.fetchall()
    #return list(data)
    print(list(data1))
    cur.execute("SELECT     * from tbl_brand")
    data2 = cur.fetchall()
    #return list(data)
    print(list(data2))
    return render(request, 'user/shop.html', {'mydata': data,'catdata': data1,'bdata':data2})

def aboutuspageview(request):
    return render(request,'user/aboutus.html')

def contactpageview(request):
    return render(request,'user/contact.html')
def homepageview(request):
    cur.execute("select * from tbl_product limit 0,6")
    mydata=cur.fetchall()
    return render(request,'user/home.html',{'mydata':mydata})

def detailspageview(request,id):
    cur.execute ("select * from tbl_product where product_id ='{}'".format(id))
    data = cur.fetchone()
    cur.execute ("select * from tbl_product_image where product_id ='{}'".format(id))
    data1 = cur.fetchall()
    return render(request,'user/details.html',{'mydata':data,'imagedata':data1})
 
def userhome(request):
   return render(request,'user/userhome.html')

def forgotpageview(request):
    return render(request,'user/forgot.html')
def userloginpageview(request):
   return render(request,'user/user-login.html')
def userloginpage(request):
   return redirect(userloginpageview)

def userlogout(request):
    del request.session['user_email']
    del request.session['user_id']
    response=redirect(userloginpageview)
    response.delete_cookie('user_id')
    response.delete_cookie('user_email')
    return response

def loginprocess(request):
    uemail= request.POST['txt1']
    upassword=request.POST['txt2']
    cur.execute ("select * from tbl_customer where customer_email='{}' and customer_password='{}'".format(uemail,upassword))
    data = cur.fetchone()
    if data is not None:
        if len(data) > 0:
            user_db_id = data[0]
            user_db_email = data[4]
            request.session['user_id']=user_db_id
            request.session['user_email']=user_db_email
            response=redirect(userhome)
            response.set_cookie('user_id',user_db_id)
            response.set_cookie('user_email',user_db_email) 
            return response
        else:
            messages.success(request,'login failed!')
            return render(request,'user/user-login.html')
    messages.success(request,'login failed!')
    return render(request,'user/user-login.html')

def mailsenddemo(request):
    subject='Django Mail Demo'
    message='Hello How  are   you?'
    email_from=settings.EMAIL_HOST_USER
    recipient_list=['prajapatiritu1507@gmail.com']
    send_mail(subject,message,email_from,recipient_list)
    return HttpResponse("Mail Sent")
def mailsendprocess(request):
    subject=request.POST['txt2']
    message=request.POST['txt3']
    recipient_list=[request.POST['txt1'],]
    email_from=settings.EMAIL_HOST_USER
    send_mail(subject,message,email_from,recipient_list)
    return HttpResponse("Mail Sent")


def userhome(request):
    if 'user_email' in request.COOKIES and request.session.has_key('user_email'):
        admin_emails= request.session['user_email']
        admin_emailc=request.COOKIES['user_email']
        print("session email is"+admin_emails)
        print("cookie email is"+admin_emailc)
        return render(request,'user/userhome.html')
    else:
        return redirect(userloginpageview)

def changepasswordpageview(request):
   return render(request,'user/changepassword.html')
def changepasswordpage(request):
   return redirect(changepasswordpageview)
def changepasswordprocess(request):
    print(request.session['user_id'])
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        user_id = request.session['user_id']
        opass=request.POST['opass']
        npass=request.POST['npass']
        cpass=request.POST['cpass']
        cur.execute("select * from tbl_customer where customer_id='{}'".format(user_id))
        db_data=cur.fetchone()
        if db_data is not None:
            if len(db_data) > 0:
                oldpassword_db= db_data[5]
                print(oldpassword_db)
                print(opass)
                if opass == oldpassword_db:
                    if npass!= cpass:
                        messages.success(request,'new and confirm password not matched')
                        return render(request,'user/changepassword.html')
                    else:
                        cur.execute("update tbl_customer set customer_password={} where customer_id={}".format(npass,user_id))
                        conn.commit()
                        messages.success(request,'password change successfully')
                        return render(request,'user/changepassword.html')
                else:
                    messages.success(request,'old password not matched')
                    return render(request,'user/changepassword.html')
            else:
                redirect(userloginpageview)
        else:
            messages.success(request,' not matched')
            redirect(userloginpageview)
    else:
        redirect(userloginpageview)

#password
def forgotpasswordpageview(request):
    return render(request,'user/user-forgot.html')
def forgotpageprocess(request):
    uemail=request.POST['txt1']
    print("aayu")
    cur.execute("select * from tbl_customer where customer_email='{}'".format(uemail))
    data=cur.fetchone()
    if data is not None:
        if len(data) > 0:
            user_db_password=data[5]
            subject='forgotpassword'
            message="hi password is"+user_db_password+"do Login"
            email_from=settings.EMAIL_HOST_USER
            recipient_list=[uemail]
            send_mail(subject,message,email_from,recipient_list)
            messages.success(request,'mail sent')
        else:
            return render(request,'user/user-login.html')
    return render(request,'user/user-forgot.html')

#contact
def contactpageview(request):
    return render(request,'user/contact.html')
def contactprocess(request):
    fname=request.POST['txt1']
    phone=request.POST['txt2']
    uemail=request.POST['txt3']
    Messages=request.POST['txt4']
    subject='Contact Us From Website'
    message= 'fname:' + fname + 'phone:'+ phone + 'uemail:' + uemail + 'Messages:' + Messages
    email_from=settings.EMAIL_HOST_USER
    recipient_list=['prajapatiritu1507@gmail.com']
    send_mail(subject,message,email_from,recipient_list)
    messages.success(request,'mail sent')
    return render(request,'user/contact.html')
 #wishlist   
def viewwishlistpageview(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        userid=request.session['user_id']
        cur.execute('''SELECT tbl_wishlist.wishlist_id,
tbl_product.product_image,
tbl_product.product_name,
tbl_product.product_price,
tbl_wishlist.product_id
from tbl_product
inner join tbl_wishlist on tbl_product.product_id=tbl_wishlist.product_id where tbl_wishlist.user_id = {}'''.format(userid))
        data=cur.fetchall()
        return render(request,'user/view-wishlist.html',{'mydata':data})
    return redirect(userloginpageview)

def addwishlist(request,id): 
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        pid=id
        user_id=request.session['user_id']
        cur.execute("INSERT INTO tbl_wishlist(product_id,user_id)VALUES('{}','{}')".format(pid,user_id))
        conn.commit()
        return redirect(viewwishlistpageview)
    else:
         return redirect(userloginpageview)
def removewishlist(request,id):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        cur.execute(" delete from tbl_wishlist  where wishlist_id='{}'".format(id))
        conn.commit()
        messages.success(request,'product removed successfully')
        return redirect(viewwishlistpageview)
    return redirect(userloginpageview)

#cart
def addtocart(request,id):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        pid=id
        qty=request.POST['pid']
        userid=request.session['user_id']
        cur.execute("INSERT INTO tbl_cart(customer_id,product_id,cart_qty)VALUES('{}','{}','{}')".format(userid,pid,qty))
        conn.commit()
        return redirect(cartview)
    else:
         return redirect(userloginpageview)
     
def cartview(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        uid = request.session['user_id']
        cur.execute('''SELECT
                    tbl_cart.cart_id,
                    tbl_product.product_image,
                    tbl_product.product_name,
                    tbl_product.product_price,
                    tbl_cart.cart_qty,
                    tbl_cart.product_id,
                    tbl_product.product_price * tbl_cart.cart_qty AS tot_price_times_qty
                    from
                    tbl_product
                    INNER JOIN tbl_cart ON
                    (tbl_product.product_id=tbl_cart.product_id)where tbl_cart.customer_id={}'''.format(uid))
        data= cur.fetchall()
        print(list(data))
        countevalue = len(data)
        res = sum(i[6] for i in data)  # Output: 15
        return render(request,'user/cart.html',{'product':data,'total':res})  
    else:
        return redirect(userloginpageview)    
    
def cartremove(request,id):
    print('------')
    print(id)
    cur.execute("delete from tbl_cart where cart_id='{}'".format(id))
    conn.commit()
    return redirect(cartview)

def placeorder(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        ordermaster_date = datetime.datetime.now().strftime ("%d-%m-%Y")
        ordermaster_status = "Pending"
        userid = request.session['user_id']
        cur.execute("INSERT INTO tbl_order(ordermaster_date,ordermaster_status,customer_id) VALUES ('{}','{}','{}')".format(ordermaster_date,ordermaster_status,userid))
        conn.commit()

        ordermaster_id = cur.lastrowid
        #Order details
        
        
        ordermaster_mobile = request.POST['smobile']
        ordermaster_address = request.POST['saddress']
        status = "pending"
        cur.execute("INSERT INTO `tbl_shipping`(`ordermaster_id`,`mobile`,`address`,`shipping_status`) VALUES ('{}','{}','{}','{}')".format(ordermaster_id,ordermaster_mobile,ordermaster_address,status))
        conn.commit()

        paymentoption = request.POST['paymentoption']
        cur.execute("INSERT INTO `tbl_payment`(`ordermaster_id`,`payment_method`) VALUES ('{}','{}')".format(ordermaster_id,paymentoption))
        conn.commit()


        uid = request.session['user_id']
        cur.execute(''' SELECT
              tbl_cart.product_id
            , tbl_cart.cart_qty
            , tbl_product.product_price
           
        FROM
            tbl_product
            INNER JOIN tbl_cart 
                ON (tbl_product.product_id = tbl_cart.product_id) WHERE tbl_cart.customer_id= {}'''.format(uid))
        data = cur.fetchall()
        for i in data:
            oid = ordermaster_id
            pid = i[0]
            pqty = i[1]
            pprice = i[2]
            cur.execute("INSERT INTO tbl_orderdetail(ordermaster_id,product_id,qty,price) VALUES ('{}','{}','{}','{}')".format(oid,pid,pqty,pprice))
            conn.commit()
        cur.execute("delete from tbl_cart where customer_id = '{}' ".format(uid))
        conn.commit()
        return redirect(thanks)
    else:
        return redirect(userloginpageview)

def thanks(request):
    return render(request,'user/thanks.html')
#vieworder
def orderview(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        user_id = request.session['user_id']
        #cur.execute("Select * from tb_feedback")
        cur.execute(
        '''SELECT
    `tbl_order`.`ordermaster_id`
    , `tbl_order`.`ordermaster_date`
    , `tbl_order`.`ordermaster_status`
    , `tbl_customer`.`customer_name`
    , `tbl_shipping`.`mobile`
    , `tbl_shipping`.`address`
    , `tbl_shipping`.`shipping_status`
    , `tbl_order`.`ordermaster_id`
FROM
    `tbl_order`
    INNER JOIN `tbl_shipping` 
        ON (`tbl_order`.`ordermaster_id` = `tbl_shipping`.`ordermaster_id`)
    INNER JOIN `tbl_customer` 
        ON (`tbl_customer`.`customer_id` = `tbl_order`.`customer_id`) where  `tbl_customer`.`customer_id` = '{}'
'''.format(user_id))
        data = cur.fetchall()
        print(list(data))
        return render(request, 'user/view-order.html', {'mydata': data})
    else:
        return redirect(userloginpageview)

def orderdetailsview(request,id):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        
        #cur.execute("Select * from tb_feedback")
        cur.execute('''SELECT
    tbl_orderdetail.orderdetail_id
    , tbl_orderdetail.ordermaster_id
    , tbl_product.product_name
    , tbl_orderdetail.qty
    , tbl_orderdetail.price
    , tbl_product.product_image

    
FROM
    tbl_product
    INNER JOIN tbl_orderdetail 
        ON (tbl_product.product_id = tbl_orderdetail.product_id) WHERE tbl_orderdetail.ordermaster_id =  '{}'
        '''.format(id))
        data = cur.fetchall()
        print(list(data))
        return render(request, 'user/view-orderdetails.html', {'mydata': data})
    else:
        return redirect(userloginpageview)
#remove-order
def orderremove(request,id):
    print('------')
    print(id)
    cur.execute("update tbl_order set ordermaster_status='Cancel'  where `ordermaster_id`={}".format(id))
    conn.commit()
    return redirect(orderview)

    

def addappointment(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        cur.execute("SELECT     * from tbl_area")
        data2 = cur.fetchall()
        cur.execute("SELECT     * from tbl_service")
        data3 = cur.fetchall()
        #return list(data)
        print(list(data2))
        print(list(data3))
        return render(request,'user/add-appointment.html',{'adata':data2,'sdata':data3})
    else:
        return redirect(userloginpageview)

#appointment
def addappointmentprocess(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        txt1 =  request.POST['txt1']
        txt2 =  request.POST['txt2']
        txt3 =  request.POST['txt3']
        txt4 =  request.POST['txt4']
        txt5 =  request.POST['txt5']
        txt6 =  request.POST['txt6']
        status = "Pending"
        userid=request.session['user_id']
        cur.execute("INSERT INTO  tbl_appointment(customer_id,appointment_date,appointment_status,service_id,appointment_details,lefteye_detail,righteye_detail,area_id)VALUES('{}','{}','{}','{}','{}','{}','{}','{}')".format(userid,txt1,status,txt2,txt3,txt4,txt5,txt6))
        conn.commit()
        return redirect(appointmentview)
    else:
         return redirect(userloginpageview)
     
def appointmentview(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        
        userid = request.session['user_id']
        cur.execute(''' Select * from tbl_appointment where customer_id='{}' '''.format(userid))
        data = cur.fetchall()
        print(list(data))
        conn.commit()
        return render(request, 'user/view-appointment.html', {'mydata': data})
    else:
        return redirect(userloginpageview)
    #remove-appointment
def appointmentremove(request,id):
    print('------')
    print(id)
    cur.execute("update tbl_appointment set appointment_status='Confirmed'  where `appointment_id`={}".format(id))
    conn.commit()
    return redirect(appointmentview)
    
def wishlistpageview(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        user_id = request.session['user_id']
        cur.execute(''' Select * from tbl_wishlist where customer_id='{}' '''.format(user_id))
        data = cur.fetchall()
        print(list(data))
        return render(request, 'user/view-wishlist.html', {'mydata': data})
    else:
        return redirect(userloginpageview)


def addfeedback(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):

        return render(request,'user/add-feedback.html')   
    else:
        return redirect(userloginpageview)

def addfeedbackprocess(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        txt1 =  request.POST['txt1']
        txt2 =  1
        cdate = datetime.datetime.now().strftime ("%d-%m-%Y")

        userid=request.session['user_id']
        cur.execute("INSERT INTO  tbl_feedback(Customer_id,Feedback_date,Feedback_detail,Product_id)VALUES('{}','{}','{}','{}')".format(userid,cdate,txt1,txt2))
        conn.commit()
        return redirect(feedbackpageview)   
    else:
        return redirect(userloginpageview)


def feedbackpageview(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        user_id = request.session['user_id']
        cur.execute(''' Select * from tbl_feedback where Customer_id='{}' '''.format(user_id))
        data = cur.fetchall()
        print(list(data))
        return render(request, 'user/view-feedback.html', {'mydata': data})
    else:
        return redirect(userloginpageview)
    
def removefeedback(request,id):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        cur.execute(" delete from tbl_feedback  where Feedback_id ='{}'".format(id))
        conn.commit()
        messages.success(request,'Feedback removed successfully')
        return redirect(feedbackpageview)
    return redirect(userloginpageview)
    
def orderviewpageview(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        user_id = request.session['user_id']
        cur.execute(''' Select * from tbl_order where customer_id='{}' '''.format(user_id))
        data = cur.fetchall()
        print(list(data))
        return render(request, 'user/view-order.html', {'mydata': data})
    else:
        return redirect(userloginpageview)

def signupprocess(request):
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
    return redirect(homepageview)


def checkout(request):
    return  render(request,'user/checkout.html')