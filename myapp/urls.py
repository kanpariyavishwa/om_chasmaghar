from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views
urlpatterns= [
    path('',views.landingpage),
    path('maildemo',views.mailsenddemo),
    path('mailprocess',views.mailsendprocess),
    path('contact',views.contactview,name='contact'),
    path('log',views.logpageview,name='log'),
    path('formbasic',views.formbasicpageview,name='formbasic'),
    path('reg',views.regpageview,name='reg'),
    path('form5',views.form5pageview,name='form5'),
    path('process',views.form5pageprocess),
    path('display',views.displaydata),
    path('delete/<int:id>',views.deletedata),
    path('edit/<int:id>',views.editdata),
    path('updateprocess',views.updatedata),
    path('proud',views.formbasicproud,name='proud'),
    #changepassword
    path('changepassword',views.changepasswordpageview),
    path('changepasswordprocess',views.changepasswordprocess),
    #userhome
    path('userhome',views.userhome),
    #dashboard
    path('mydashboard',views.mydashboardpageview),
  

#admin-login
    path('adminlogin',views.adminloginpageview,name='adminlogin'),
    path('adminlogin',views.adminloginpage),
    path('loginpageprocess',views.loginpageprocess),

    #password
    path('forgotpassword',views.forgotpasswordpageview),
    path('forgotpageprocess',views.forgotpageprocess),
    #table
    path('admin1',views.admin1pageview,name='admin1'),
    path('admin0',views.admin1pageadmin0),

    path('employee',views.employeepageview,name='employee'),
    path('employee1',views.employeepageemployee1),

    path('appointment',views.appointmentpageview,name='appointment'),
    path('appointment1',views.appointmentpageappointment1),

    path('area',views.areapageview,name='area'),
    path('area1',views.areapagearea1),

    path('brand',views.brandpageview,name='brand'),
    path('brand1',views.brandpagebrand1),

    path('attendance',views.attendancepageview,name='attendance'),
     path('attendance1',views.attendancepageattendance1),

    path('customer',views.customerpageview,name='customer'),
    path('customer1',views.customerpagecustomer1),
    
    path('category',views.categorypageview,name='category'),
    path('category1',views.categorypagecategory1),

    path('product',views.productpageview,name='product'),
    path('product1',views.productpageproduct1),

    path('productimage',views.productimagepageview,name='productimage'),
    path('productimage1',views.productimagepageproduct1),

    path('payment',views.paymentpageview,name='payment'),
    path('payment1',views.paymentpagepayment1),

    path('order',views.orderpageview,name='order'),
    path('order1',views.orderpageorder1),

    path('shipping',views.shippingpageview,name='shipping'),
    path('shipping1',views.shippingpageshipping1),

    path('salary',views.salarypageview,name='salary'),
    path('salary1',views.salarypagesalary1),

    path('feedback',views.feedbackpageview,name='feedback'),
     path('feedback1',views.feedbackpagefeedback1),


     #add-admin
     path('add-admin',views.addadminpageview,name='add-admin'),
     #data enter
     path('add-admin-process',views.addadminprocess),
     #display-admin
     path('view-admin',views.displayadmin),
     #delete
     path('admindelete/<int:id>',views.deleteadmin),
     #edit
     path('adminedit/<int:id>',views.editadmin),
     #update
     path('update-admin-process/<int:id>',views.updateadminprocess),


     #add-appointment
     path('add-appointment',views.addappointmentpageview,name='add-appointment'),
     #data enter
     path('add-appointment-process',views.addappointmentprocess),
     #display-appointment
     path('view-appointment',views.displayappointment),
     #delete
     path('appointmentdelete/<int:id>',views.deleteappointment),
     #edit
     path('appointmentedit/<int:id>',views.editappointmentpageview),
     #update
     path('update-appointment-process/<int:id>',views.updateappointmentprocess),


     #add-area
     path('add-area',views.addareapageview,name='add-area'),
     #data enter
     path('add-area-process',views.addareaprocess),
     #display-area
     path('view-area',views.displayarea),
      #delete
     path('areadelete/<int:id>',views.deletearea),
     #edit
     path('areaedit/<int:id>',views.editarea),
     #update
     path('update-area-process/<int:id>',views.updateareaprocess),

     #add-attendance
     path('add-attendance',views.addattendancepageview,name='add-attendance'),
     #data enter
     path('add-attendance-process',views.addattendanceprocess),
     #display-appointment
     path('view-attendance',views.displayattendance),
      #delete
     path('attendancedelete/<int:id>',views.deleteattendance),
     #edit
     path('attendanceedit/<int:id>',views.editattendance),
     #update
     path('update-attendance-process/<int:id>',views.updateattendanceprocess),

     #add-brand
     path('add-brand',views.addbrandpageview,name='add-brand'),
     #data enter
      path('add-brand-process',views.addbrandprocess),
     #display-brand
     path('view-brand',views.displaybrand),
     #delete
     path('branddelete/<int:id>',views.deletebrand),
     #edit
     path('brandedit/<int:id>',views.editbrand),
     #update
     path('update-brand-process/<int:id>',views.updatebrandprocess),

     #add-category
     path('add-category',views.addcategorypageview,name='add-category'),
     #data enter
     path('add-category-process',views.addcategoryprocess),
     #display-category
     path('view-category',views.displaycategory),
     #delete
     path('categorydelete/<int:id>',views.deletecategory),
     #edit
     path('categoryedit/<int:id>',views.editcategory),
     #update
     path('update-category-process/<int:id>',views.updatecategoryprocess),

     #add-customer
     path('add-customer',views.addcustomerpageview,name='add-customer'),
     #data enter
     path('add-customer-process',views.addcustomerprocess),
     #display-customer
     path('view-customer',views.displaycustomer),
      #delete
     path('customerdelete/<int:id>',views.deletecustomer),
     #edit
     path('customeredit/<int:id>',views.editcustomer),
     #update
     path('update-customer-process/<int:id>',views.updatecustomerprocess),

     #add-employee
     path('add-employee',views.addemployeepageview,name='add-employee'),
     #data enter
     path('add-employee-process',views.addemployeeprocess),
     #display-employee
     path('view-employee',views.displayemployee),
     #delete
     path('employeedelete/<int:id>',views.deleteemployee),
     #edit
     path('employeeedit/<int:id>',views.editemployee),
     #update
     path('update-employee-process/<int:id>',views.updateemployeeprocess),

     #add-feedback
     path('add-feedback',views.addfeedbackpageview,name='add-feedback'),
     #data enter
     path('add-feedback-process',views.addfeedbackprocess),
     #display-feedback
     path('view-feedback',views.displayfeedback),
     #delete
     path('feedbackdelete/<int:id>',views.deletefeedback),
     #edit
     path('feedbackedit/<int:id>',views.editfeedback),
     #update
     path('update-feedback-process/<int:id>',views.updatefeedbackprocess),

     #add-order
     path('add-order',views.addorderpageview,name='add-order'),
     #data enter
     path('add-order-process',views.addorderprocess),
     #display-order
     path('view-order',views.displayorder),
     #delete
     path('orderdelete/<int:id>',views.deleteorder),
     #edit
     path('orderedit/<int:id>',views.editorder),
     #update
     path('update-order-process/<int:id>',views.updateorderprocess),

      #add-orderdetail
     path('add-orderdetail',views.addorderdetailpageview,name='add-orderdetail'),
     #data enter
     path('add-orderdetail-process',views.addorderdetailprocess),
     #display-orderdetail
     path('view-orderdetail',views.displayorderdetail),
      #delete
     path('orderdetaildelete/<int:id>',views.deleteorderdetail),
     #edit
     path('orderdetailedit/<int:id>',views.editorderdetail),
     #update
     path('update-orderdetail-process/<int:id>',views.updateorderdetailprocess),

      #add-payment
     path('add-payment',views.addpaymentpageview,name='add-payment'),
     #data enter
      path('add-payment-process',views.addpaymentprocess),
     #display-payment
     path('view-payment',views.displaypayment),
     #delete
     path('paymentdelete/<int:id>',views.deletepayment),
     #edit
     path('paymentedit/<int:id>',views.editpayment),
     #update
     path('update-payment-process/<int:id>',views.updatepaymentprocess),


     #add-product
     path('add-product',views.addproductpageview,name='add-product'),
     #data enter
     path('add-product-process',views.addproductprocess),
     #display-product
     path('view-product',views.displayproduct),
     #delete
     path('productdelete/<int:id>',views.deleteproduct),
     #edit
     path('productedit/<int:id>',views.editproduct),
     #update
     path('update-product-process/<int:id>',views.updateproductprocess),

     #add-productimage
     path('add-productimage',views.addproductimagepageview,name='add-productimage'),
     #data enter
      path('add-productimage-process',views.addproductimageprocess),
     #display-productimage
     path('view-productimage',views.displayproductimage),
     #delete
     path('productimagedelete/<int:id>',views.deleteproductimage),
     #edit
     path('productimageedit/<int:id>',views.editproductimage),
     #update
     path('update-productimage-process/<int:id>',views.updateproductimageprocess),

     #add-salary
     path('add-salary',views.addsalarypageview,name='add-salary'),
     #data enter
      path('add-salary-process',views.addsalaryprocess),
     #display-salary
     path('view-salary',views.displaysalary),
     #delete
     path('salarydelete/<int:id>',views.deletesalary),
     #edit
     path('salaryedit/<int:id>',views.editsalary),
     #update
     path('update-salary-process/<int:id>',views.updatesalaryprocess),

      #add-shipping
     path('add-shipping',views.addshippingpageview,name='add-shipping'),
     #data enter
     path('add-shipping-process',views.addshippingprocess),
     #display-shipping
     path('view-shipping',views.displayshipping),
     #delete
     path('shippingdelete/<int:id>',views.deleteshipping),
     #edit
     path('shippingedit/<int:id>',views.editshipping),
     #update
     path('update-shipping-process/<int:id>',views.updateshippingprocess),


    #add-subcategory
     path('add-subcategory',views.addsubcategorypageview,name='add-subcategory'),
     #data enter
     path('add-subcategory-process',views.addsubcategoryprocess),
     #display-category
     path('view-subcategory',views.displaysubcategory),
     #delete
     path('subcategorydelete/<int:id>',views.deletesubcategory),
     #edit
     path('subcategoryedit/<int:id>',views.editsubcategory),
     #update
     path('update-subcategory-process/<int:id>',views.updatesubcategoryprocess),

     #service
      #add
     path('add-service',views.addservicepageview,name='add-service'),
     #data enter
     path('add-service-process',views.addserviceprocess),
     #display-area
     path('view-service',views.displayservice),
      #delete
     path('servicedelete/<int:id>',views.deleteservice),
     #edit
     path('serviceedit/<int:id>',views.editservice),
     #update
     path('update-service-process/<int:id>',views.updateserviceprocess),

   path('reportproduct',views.reportproduct,name='reportproduct'),
    path('reportproduct1',views.reportproduct1,name='reportproduct1'),
    
    path('reportproduct2',views.reportproduct1,name='reportproduct1'),
    path('reportproductb1',views.reportproductb1,name='reportproductb1'),
    path('reportproductb2',views.reportproductb2,name='reportproductb2'),
    
    path('reportorder',views.reportorder,name='reportorder'),
    path('reportorder2',views.reportorder2,name='reportorder2'),
    
    path('reportorder3',views.reportorder3,name='reportorder3'),
    path('reportorder4',views.reportorder4,name='reportorder4'),

]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
