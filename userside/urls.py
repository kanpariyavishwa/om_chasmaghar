from django.urls import path
from . import views
urlpatterns= [
 
   path('',views.loginpageview,name='login'),
   
   
   path('aboutus',views.aboutuspageview,name='aboutus'),
   path('contact',views.contactpageview,name='contact'),
   path('home',views.homepageview,name='home'),
    #contact
    path('contact',views.contactpageview),
    path('contactprocess',views.contactprocess),
   
    #Login
     #register
     path('signupprocess',views.signupprocess),
      path('signup',views.signuppageview,name='signup'),
   path('login',views.loginpageview,name='login'),
   path('userlogin',views.userloginpageview,name='userlogin'),
   path('userlogin',views.userloginpage),
   path('loginprocess',views.loginprocess),
   path('forgotpassword',views.forgotpasswordpageview),
   path('forgotpageprocess',views.forgotpageprocess),
 path('forgot',views.forgotpageview,name='forgot'),
  path('userlogout',views.userlogout,name='userlogout'),

    #userhome
    path('userhome',views.userhome),
    #changepassword
    path('changepassword',views.changepasswordpageview),
    path('changepasswordprocess',views.changepasswordprocess),
    
    
    #details
    path('shop',views.shoppageview,name='shop'),
        path('productsearch',views.productsearch,name='shop'),

    path('details/<int:id>',views.detailspageview,name='details'),
    path('category/<int:id>',views.productlistingbycategory,name='productlistingbycategory'),
    path('brand/<int:id>',views.productlistingbybrand,name='productlistingbybrand'),

    #add wishlist
    path('addwishlist/<int:id>',views.addwishlist,name='addwishlist'),
    path('viewwishlist',views.viewwishlistpageview),
    path('removewishlist/<int:id>',views.removewishlist),
     #shop
     
     #cart
     path('cart',views.cartview,name='cart'),
  
    #cart
    path('addtocart/<int:id>',views.addtocart,name='addtocart'),
    path('cartview',views.cartview,name='cartview'),
    path('cartremove/<int:id>',views.cartremove,name='cartremove'),
    #order
    path('placeorder',views.placeorder,name='placeorder'),
   
    
    path('thanks',views.thanks,name='thanks'),
    #appointment
    path('addappointment',views.addappointment,name='addappointment'),
    path('addappointmentprocess',views.addappointmentprocess),
    path('appointmentremove/<int:id>',views.appointmentremove,name='appointmentremove'),
   
      #orderview
      path('orderview',views.orderview,name='orderview'),
      path('orderdetailsview/<int:id>',views.orderdetailsview,name='orderdetailsview'),
       path('orderremove/<int:id>',views.orderremove,name='orderremove'),
      

    path('addfeedback',views.addfeedback,name='addappointment'),
    path('addfeedbackprocess',views.addfeedbackprocess),
   path('viewfeedback',views.feedbackpageview,name='feedback'),
   path('viewappointment',views.appointmentview,name='appointment'),
      path('removefeedback/<int:id>',views.removefeedback,name='removefeedback'),
        path('checkout', views.checkout, name='checkout'),

]
