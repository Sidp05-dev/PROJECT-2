import random
import time
import datetime
from tkinter import *
from tkinter import ttk
import tkinter.messagebox
def main():
    root=Tk()
    app=windows1(root)
    root.mainloop()
class windows1: #The first window which appears on code execution
    def __init__(self,master): 
        self.master=master
        self.master.title(" Hospital Management System (Dhanwantari)") #Title
        self.master.geometry('1350x750+0+0')
        self.frame=Frame(self.master)
        self.frame.pack()

        self.Username=StringVar()
        self.Password=StringVar()

        #Configurations for labels and frames

        self.LabelTitle=Label(self.frame,text="   Hospital Management System (Dhanwantari)   ",font=("arial",40,"bold"),bd=10,relief="groove")
        self.LabelTitle.grid(row=0,column=0,columnspan=2,pady=20)

        self.Loginframe1=Frame(self.frame, width=1000,height=300,bd=10,relief="ridge")
        self.Loginframe1.grid(row=1,column=0)

        self.Loginframe2=Frame(self.frame, width=1000,height=100,bd=10,relief="ridge")
        self.Loginframe2.grid(row=2,column=0,pady=15)

        self.Loginframe3=Frame(self.frame, width=1000,height=200,bd=10,relief="ridge")
        self.Loginframe3.grid(row=6,column=0,pady=5)

        self.button_reg=Button(self.Loginframe3,text="Patient Registration",state=DISABLED, font=("arial",15,"bold"),command=self.Registration_window)
        self.button_reg.grid(row=0,column=0,padx=10,pady=10)

        self.button_Hosp=Button(self.Loginframe3,text="Hospital Management",state=DISABLED, font=("arial",15,"bold"),command=self.Hospital_window)
        self.button_Hosp.grid(row=0,column=1,padx=10,pady=10)

        self.button_Dr_appt=Button(self.Loginframe3,text="Doctor Management",state=DISABLED, font=("arial",15,"bold"),command=self.Dr_Appoint_window)
        self.button_Dr_appt.grid(row=0,column=2,padx=10,pady=10)

        self.LabelUsername=Label(self.Loginframe1,text="User Name",font=("arial",20,"bold"),bd=3)
        self.LabelUsername.grid(row=0,column=0)

        self.textUsername=Entry(self.Loginframe1,font=("arial",20),bd=3,textvariable=self.Username)#For entering the username
        self.textUsername.grid(row=0,column=1,padx=40,pady=15)

        self.LabelPassword=Label(self.Loginframe1,text="Password",font=("arial",20,"bold"),bd=3)#For entering the password
        self.LabelPassword.grid(row=1,column=0)

        self.textPassword=Entry(self.Loginframe1,font=("arial",20,"bold"),show="*",bd=3,textvariable=self.Password)#Password will be displayed as *
        self.textPassword.grid(row=1,column=1,padx=40,pady=15)
        #Buttons
        self.button_login=Button(self.Loginframe2,text="Login",width=20,font=("arial",18,"bold"),command=self.login_system)
        self.button_login.grid(row=0,column=0,padx=10,pady=10)

        self.button_Reset=Button(self.Loginframe2,text="Reset",width=20,font=("arial",18,"bold"),command=self.reset_btn)
        self.button_Reset.grid(row=0,column=3,padx=10,pady=10)

        self.button_Exit=Button(self.Loginframe2,text="Exit",width=20,font=("arial",18,"bold"), command=self.Exit_btn)
        self.button_Exit.grid(row=0,column=6,padx=10,pady=10)

    def login_system(self):
        user=self.Username.get()
        pswd=self.Password.get()

        if(user==str("admin") and (pswd==str("1234"))): #Username - admin, Password - 1234 used for login
            self.button_reg.config(state=NORMAL) #The patient registration, hospital management and doctor management windows will be disabled
                                                 #until you enter the correct username and password.
            self.button_Hosp.config(state=NORMAL)
            self.button_Dr_appt.config(state=NORMAL)
            
        else:
            tkinter.messagebox.askokcancel("Hospital Management System (Dhanwantari)","You have entered an invalid username or password")
            self.button_reg.config(state=DISABLED)
            self.button_Hosp.config(state=DISABLED)
            self.button_Dr_appt.config(state=DISABLED)
            

            self.Username.set("") #The username and password columns will become blank once you enter an invalid username or password
            self.Password.set("")
            self.textUsername.focus()

    def reset_btn(self): #Reset button
        self.button_reg.config(state=DISABLED)
        self.button_Hosp.config(state=DISABLED)
        self.button_Dr_appt.config(state=DISABLED)

        self.Username.set("")
        self.Password.set("")
        self.textUsername.focus()

    def Exit_btn(self): #Exit button
        self.Exit_btn=tkinter.messagebox.askyesno("Hospital Management System (Dhanwantari)","Are you sure you want to exit?")#On clicking the exit button,
        #this message will occur
        if self.Exit_btn>0:
            self.master.destroy()
            return

        
    def Registration_window(self):
        self.newWindow=Toplevel(self.master)
        self.app=Registration(self.newWindow)
        
    def Hospital_window(self):
        self.newWindow=Toplevel(self.master)
        self.app=Hospital(self.newWindow)
        
    def Dr_Appoint_window(self):
        self.newWindow=Toplevel(self.master)
        self.app=Doctor(self.newWindow)
        
        
class Registration: #Patient registration window
    def __init__(self,root):
        self.root=root
        self.root.title("Patient Registration System")
        self.root.geometry("1350x750+0+0")
        self.root.configure(background="black")

        Date_of_Registration=StringVar()
        Date_of_Registration.set(time.strftime("%d/%m/%y")) #Date is set by default

        #Entries

        Ref=StringVar()
        Mobile_no=StringVar()
        Pincode=StringVar()
        Address=StringVar()
        Firstname=StringVar()
        Lastname=StringVar()

        var1=StringVar()
        var2=StringVar()
        var3=StringVar()
        var4=StringVar()
        var5=IntVar()

        Membership=StringVar()
        Membership.set("0")

        def exitbtt(): #Exit button
            exitbtt=tkinter.messagebox.askyesno("Patient Registration Form","Are you sure you want to exit? ")#On clicking the exit button,
        #this message will occur

            if exitbtt>0:
                root.destroy()
            else:
                self.newWindow=Toplevel(self.master)
                self.app=Registration(self.newWindow)
                return

        def resetbtt(): #Reset button
            Firstname.set("") #All the columns will become blank
            Ref.set("")
            Mobile_no.set("")
            Pincode.set("")
            Address.set("")
            Firstname.set("")
            Lastname.set("")
            var1.set("")
            var2.set("")
            var3.set("")
            var4.set("")
            var5.set("")
            Membership.set("")
            member_gendercmb.current(0)
            member_id_proofcmb.current(0)
            member_memtypecmb.current(0)
            member_paymentwithcmb.current(0)
            member_membershiptxt(state=DISABLED)

        def resetbtt():#On clicking the reset button,
        #this message will occur

            resetbtt=tkinter.messagebox.askyesno("Patient Registration Form","Do you want to add a new record")
            if resetbtt>0:
                resetbtt()
            elif resetbtt<=0:
                resetbtt()
                detail_labeltxt.delete("1.0",END)
                return

        def Reference_number(): #On clicking the reference number button, a random number between 100000000000 and 999999999999 will occur
            ranumber=random.randint(100000,999999)
            randomnumber=str(ranumber)
            Ref.set(randomnumber)

        def membership_fees():
            if(var5.get()==1):
                member_membershiptxt.configure(state=NORMAL)
                item=float(15000)
                Membership.set("Rs. "+str(item)+"0")
            elif(var5.get()==0):
                member.membershiptxt.configure(state=DISABLED)
                Membership.set("0")

        def Reciept():#Reciept column
            Reference_number()
            detail_labeltxt.insert(END,"    "+Date_of_Registration.get()+"  \t"+Ref.get()+" \t"+Firstname.get()+'   \t'+Lastname.get()+"   \t"+\
                                   Mobile_no.get()+'   \t'+Address.get()+"   \t\t"+Pincode.get()+"   \t\t"+member_gendercmb.get()+"\t\t"+Membership.get()\
                                   +"\n")
            
        title=Label(self.root,text="Patient Registration Form",font=("arial",30,"bold"),bd=5,relief=GROOVE,bg="#E6005C",fg="#000000")
        title.pack(side=TOP,fill=X)

        Manage_Frame=Frame(self.root,bd=4,relief=RIDGE,bg="#001a66")
        Manage_Frame.place(x=20,y=100,width=450,height=630)

        detail_frame=Frame(self.root,relief=RIDGE,bg="#001a66")
        detail_frame.place(x=500,y=100,width=820,height=630)

        #Labels and text entry

        Cus_title=Label(Manage_Frame,text="Customer Details",font=("arial",20,"bold"),bg="#001a66",fg="white")
        Cus_title.grid(row=0,columnspan=2,pady=5)

        member_datelbl=Label(Manage_Frame,text="Date",font=("arial",15,"bold"),bg="#001a66",fg="white")
        member_datelbl.grid(row=1,column=0,pady=5,padx=10,sticky="w")

        member_datetxt=Entry(Manage_Frame,font=("arial",15,"bold"),textvariable=Date_of_Registration)
        member_datetxt.grid(row=1,column=1,pady=5,padx=10,sticky="w")

        member_reflbl=Label(Manage_Frame,text="Patient ID",font=("arial",15,"bold"),bg="#001a66",fg="white")
        member_reflbl.grid(row=2,column=0,pady=5,padx=10,sticky="w")

        member_reftxt=Entry(Manage_Frame,font=("arial",15,"bold"),state=DISABLED,text=Ref)
        member_reftxt.grid(row=2,column=1,pady=5,padx=10,sticky="w")

        member_fnamelbl=Label(Manage_Frame,text="First Name",font=("arial",15,"bold"),bg="#001a66",fg="white")
        member_fnamelbl.grid(row=3,column=0,pady=5,padx=10,sticky="w")

        member_fnametxt=Entry(Manage_Frame,font=("arial",15,"bold"),textvariable=Firstname)
        member_fnametxt.grid(row=3,column=1,pady=5,padx=10,sticky="w")

        member_lnamelbl=Label(Manage_Frame,text="Last Name",font=("arial",15,"bold"),bg="#001a66",fg="white")
        member_lnamelbl.grid(row=4,column=0,pady=5,padx=10,sticky="w")

        member_lnametxt=Entry(Manage_Frame,font=("arial",15,"bold"),textvariable=Lastname)
        member_lnametxt.grid(row=4,column=1,pady=5,padx=10,sticky="w")

        member_mobilelbl=Label(Manage_Frame,text="Mobile No",font=("arial",15,"bold"),bg="#001a66",fg="white")
        member_mobilelbl.grid(row=5,column=0,pady=5,padx=10,sticky="w")

        member_mobiletxt=Entry(Manage_Frame,font=("arial",15,"bold"),textvariable=Mobile_no)
        member_mobiletxt.grid(row=5,column=1,pady=5,padx=10,sticky="w")

        member_addresslbl=Label(Manage_Frame,text="Address",font=("arial",15,"bold"),bg="#001a66",fg="white")
        member_addresslbl.grid(row=6,column=0,pady=5,padx=10,sticky="w")

        member_addresstxt=Entry(Manage_Frame,font=("arial",15,"bold"),textvariable=Address)
        member_addresstxt.grid(row=6,column=1,pady=5,padx=10,sticky="w")

        member_pincodelbl=Label(Manage_Frame,text="Pincode",font=("arial",15,"bold"),bg="#001a66",fg="white")
        member_pincodelbl.grid(row=7,column=0,pady=5,padx=10,sticky="w")

        member_pincodetxt=Entry(Manage_Frame,font=("arial",15,"bold"),textvariable=Pincode)
        member_pincodetxt.grid(row=7,column=1,pady=5,padx=10,sticky="w")

        member_genderlbl=Label(Manage_Frame,text="Gender",font=("arial",15,"bold"),bg="#001a66",fg="white")
        member_genderlbl.grid(row=8,column=0,pady=5,padx=10,sticky="w")

        #Options

        member_gendercmb=ttk.Combobox(Manage_Frame,text=var4,state="readonly",font=("arial",15,"bold"),width=19)
        member_gendercmb['values']=("","Male","Female","Other")
        member_gendercmb.current(0)
        member_gendercmb.grid(row=8,column=1,pady=5,padx=10,sticky="w")

        member_id_prooflbl=Label(Manage_Frame,text="ID Proof",font=("arial",15,"bold"),bg="#001a66",fg="white")
        member_id_prooflbl.grid(row=9,column=0,pady=5,padx=10,sticky="w")

        member_id_proofcmb=ttk.Combobox(Manage_Frame,text=var3,state="readonly",font=("arial",15,"bold"),width=19)
        member_id_proofcmb['values']=("","Adhaar Card","Passport","Driving License","Pan Card","Student ID")
        member_id_proofcmb.current(0)
        member_id_proofcmb.grid(row=9,column=1,pady=5,padx=10,sticky="w")

        member_memtypelbl=Label(Manage_Frame,text="Member Type",font=("arial",15,"bold"),bg="#001a66",fg="white")
        member_memtypelbl.grid(row=10,column=0,pady=5,padx=10,sticky="w")

        member_memtypecmb=ttk.Combobox(Manage_Frame,text=var2,state="readonly",font=("arial",15,"bold"),width=19)
        member_memtypecmb['values']=("","Ayushman Card","Insurance","Pay Immediately","Pay when leaving")
        member_memtypecmb.current(0)
        member_memtypecmb.grid(row=10,column=1,pady=5,padx=10,sticky="w")

        member_paymentwithlbl=Label(Manage_Frame,text="Pay Through",font=("arial",15,"bold"),bg="#001a66",fg="white")
        member_paymentwithlbl.grid(row=11,column=0,pady=5,padx=10,sticky="w")

        member_paymentwithcmb=ttk.Combobox(Manage_Frame,text=var1,state="readonly",font=("arial",15,"bold"),width=19)
        member_paymentwithcmb['values']=("","Cash","Debit Card - RuPay","Debit Card - Visa","Debit Card - Mastercard","Credit Card","Phonepe","GooglePay",\
                                         "Paytm") #Options for payment
        member_paymentwithcmb.current(0)
        member_paymentwithcmb.grid(row=11,column=1,pady=5,padx=10,sticky="w")

        member_membership=Checkbutton(Manage_Frame,text="Membership Fees",variable=var5,onvalue=1,offvalue=0,font=("arial",15,"bold"),bg="#001a66",\
                                      fg="white",command=membership_fees)
        member_membership.grid(row=12,column=0,sticky="w")
        member_membershiptxt=Entry(Manage_Frame,font=("arial",15,"bold"),state=DISABLED,justify=RIGHT,textvariable=Membership)
        member_membershiptxt.grid(row=12,column=1,pady=5,padx=10,sticky="w")



        detail_frame=Frame(self.root,relief=RIDGE,bg="#001a66")
        detail_frame.place(x=500,y=100,width=1820,height=630)

        detail_label=Label(detail_frame,font=("arial",11,"bold"),pady=10,padx=2,width=95,text="Date       Ref Id       Firstname       Lastname      \
Mobile No.       Address       Pincode       Gender       Membership")
        detail_label.grid(row=0,column=0,columnspan=4)
        detail_labeltxt=Text(detail_frame,width=123,height=34,font=("arial",10))
        detail_labeltxt.grid(row=1,column=0,columnspan=4)

        #Buttons

        recieptbtn=Button(detail_frame,padx=15,bd=5,font=("arial",12,"bold"),bg="#ff9966",width=20,text="Reciept",command=Reciept)
        recieptbtn.grid(row=2,column=0)

        resetbtn=Button(detail_frame,padx=15,bd=5,font=("arial",12,"bold"),bg="#ff9966",width=20,text="Reset",command=resetbtt)
        resetbtn.grid(row=2,column=1)

        exitbtn=Button(detail_frame,padx=15,bd=5,font=("arial",12,"bold"),bg="#ff9966",width=20,text="Exit",command=exitbtt)
        exitbtn.grid(row=2,column=2)
        
        

class Hospital: #Hospital management
    def __init__(self,root):
        self.root=root
        self.root.title("Hospital Management System")
        self.root.geometry("1700x900+0+0")
        self.root.configure(background="black")

        Date_of_Registration=StringVar()
        Date_of_Registration.set(time.strftime("%d/%m/%y"))

        Ref=StringVar()
        cmbTabletNames=StringVar()
        HospitalCode=StringVar()
        Number_of_Tablets=StringVar()
        Lot=StringVar()
        IssuedDate=StringVar()
        ExpiryDate=StringVar()
        DailyDose=StringVar()
        SideEffects=StringVar()
        MoreInformation=StringVar()
        StorageAdvice=StringVar()
        Medication=StringVar()
        PatientId=StringVar()
        PatientNHnumver=StringVar()
        PatientName=StringVar()
        Dateofbirth=StringVar()
        PatientAddress=StringVar()
        Prescription=StringVar()
        NHSnumber=StringVar()

        def Reference_numfunc(): #On clicking the reference number button, a random number between 100000000000 and 999999999999 will occur
            ranumber=random.randint(100000000000,999999999999)
            randomnumber=str(ranumber)
            Ref.set(randomnumber)

        def prescriptionfunc():
            Reference_numfunc()
            TextPrescription.insert(END,"Patient ID:\t\t"+PatientId.get()+"\n")
            TextPrescription.insert(END,"Patient Name:\t\t"+PatientName.get()+"\n")
            TextPrescription.insert(END,"Tablet:\t\t"+cmbTabletNames.get()+"\n")
            TextPrescription.insert(END,"No.of tablets:\t\t"+Number_of_Tablets.get()+"\n")
            TextPrescription.insert(END,"Daily Dosage:\t\t"+DailyDose.get()+"\n")
            TextPrescription.insert(END,"Issue Date:\t\t"+IssuedDate.get()+"\n")
            TextPrescription.insert(END,"Expiry Date:\t\t"+ExpiryDate.get()+"\n")
            TextPrescription.insert(END,"Storage:\t\t"+StorageAdvice.get()+"\n")

        def prescriptiondatafunc():
            Reference_numfunc()
            TextPrescriptionData.insert(END,Date_of_Registration.get()+"\t"+Ref.get()+"\t\t"+PatientName.get()+"\t\t"+Dateofbirth.get()+"\t\t"+\
                                        NHSnumber.get()+"\t"+cmbTabletNames.get()+"\t\t"+Number_of_Tablets.get()+"\t\t"+IssuedDate.get()+\
                                        "\t\t"+ExpiryDate.get()+"\t\t"+DailyDose.get()+"\t\t"+StorageAdvice.get()+"\n")
            return

        def exitbtn():
            exitbtn=tkinter.messagebox.askyesno("Hospital Management System","Are you sure you want to exit?") #On clicking the exit button,
        #this message will occur

            if exitbtn>0:
                root.destroy()
                return
        def deletefunc(): #This will delete all the data stored
            Ref.set("")
            cmbTabletNames.set("")
            HospitalCode.set("")
            Number_of_Tablets.set("")
            Lot.set("")
            IssuedDate.set("")
            ExpiryDate.set("")
            DailyDose.set("")
            SideEffects.set("")
            MoreInformation.set("")
            StorageAdvice.set("")
            Medication.set("")
            PatientId.set("")
            PatientNHnumver.set("")
            PatientName.set("")
            Dateofbirth.set("")
            PatientAddress.set("")
            Prescription.set("")
            NHSnumber.set("")
            TextPrescription.delete("1.0",END)
            TextPrescriptionData.delete("1.0",END)
            return
        def resetfunc():#Reset
            Ref.set("")
            cmbTabletNames.set("")
            HospitalCode.set("")
            Number_of_Tablets.set("")
            Lot.set("")
            IssuedDate.set("")
            ExpiryDate.set("")
            DailyDose.set("")
            SideEffects.set("")
            MoreInformation.set("")
            StorageAdvice.set("")
            Medication.set("")
            PatientId.set("")
            PatientNHnumver.set("")
            PatientName.set("")
            Dateofbirth.set("")
            PatientAddress.set("")
            Prescription.set("")
            NHSnumber.set("")
            TextPrescription.delete("1.0",END)

        title=Label(self.root,text="Hospital Management System",font=("arial",42,"bold"),bd=5,relief=GROOVE,bg="#2eb8b8",fg="black")
        title.pack(side=TOP,fill=X)

        Manage_Frame=Frame(self.root,width=1510,height=400,bd=5,relief=RIDGE,bg="#0099cc")
        Manage_Frame.place(x=10,y=80)

        Button_Frame=Frame(self.root,width=1510,height=55,bd=4,relief=RIDGE,bg="#328695")
        Button_Frame.place(x=10,y=460)

        Data_Frame=Frame(self.root,width=1510,height=270,bd=4,relief=RIDGE,bg="#266e73")
        Data_Frame.place(x=10,y=510)

        Data_FrameLeft=LabelFrame(Manage_Frame,width=1050,text="General Information",font=("arial",20,"italic bold"),height=390,bd=7,relief=RIDGE,\
                                  bg="#0099cc")
        Data_FrameLeft.pack(side=LEFT)

        Data_FrameRight=LabelFrame(Manage_Frame,width=1050,text="Prescription",font=("arial",15,"italic bold"),height=390,bd=7,relief=RIDGE,bg="#0099cc")
        Data_FrameRight.pack(side=RIGHT)

        Data_Framedata=LabelFrame(Data_Frame,width=1050,text="Prescription Data",font=("arial",12,"italic"),height=390,bd=4,relief=RIDGE,bg="#3eb7bb")
        Data_Framedata.pack(side=LEFT)

        Datelbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Date",padx=2,bg="#0099cc")
        Datelbl.grid(row=0,column=0,padx=10,pady=5,sticky=W)
        Datetxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=Date_of_Registration)
        Datetxt.grid(row=0,column=1,padx=10,pady=5,sticky=E)

        Reflbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Reference Number",padx=2,bg="#0099cc")
        Reflbl.grid(row=1,column=0,padx=10,pady=5,sticky=W)
        Reftxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,state=DISABLED,textvariable=Ref)
        Reftxt.grid(row=1,column=1,padx=10,pady=5,sticky=E)

        PatientIdlbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Patient ID",padx=2,bg="#0099cc")
        PatientIdlbl.grid(row=2,column=0,padx=10,pady=5,sticky=W)
        PatientIdtxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=PatientId)
        PatientIdtxt.grid(row=2,column=1,padx=10,pady=5,sticky=E)

        PatientNamelbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Patient Name",padx=2,bg="#0099cc")
        PatientNamelbl.grid(row=3,column=0,padx=10,pady=5,sticky=W)
        PatientNametxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=PatientName)
        PatientNametxt.grid(row=3,column=1,padx=10,pady=5,sticky=E)

        Dateofbirthlbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Date Of Birth",padx=2,bg="#0099cc")
        Dateofbirthlbl.grid(row=4,column=0,padx=10,pady=5,sticky=W)
        Dateofbirthtxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=Dateofbirth)
        Dateofbirthtxt.grid(row=4,column=1,padx=10,pady=5,sticky=E)

        Addresslbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Address",padx=2,bg="#0099cc")
        Addresslbl.grid(row=5,column=0,padx=10,pady=5,sticky=W)
        Addresstxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=PatientAddress)
        Addresstxt.grid(row=5,column=1,padx=10,pady=5,sticky=E)

        NHSnumberlbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="NHS Number",padx=2,bg="#0099cc")
        NHSnumberlbl.grid(row=6,column=0,padx=10,pady=5,sticky=W)
        NHSnumbertxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=NHSnumber)
        NHSnumbertxt.grid(row=6,column=1,padx=10,pady=5,sticky=E)

        NHSnumberlbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="NHS Unique Number",padx=2,bg="#0099cc")
        NHSnumberlbl.grid(row=6,column=0,padx=10,pady=5,sticky=W)
        NHSnumbertxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=NHSnumber)
        NHSnumbertxt.grid(row=6,column=1,padx=10,pady=5,sticky=E)

        Tabletlbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Tablet",padx=2,bg="#0099cc")
        Tabletlbl.grid(row=7,column=0,padx=10,pady=5,sticky=W)

        Tabletcmb=ttk.Combobox(Data_FrameLeft,textvariable=cmbTabletNames,width=25,state="readonly",font=("arial",12,"bold"))#Tablets
        Tabletcmb['values']=("","Paracetamol","Dan-p","Dio-l One","Calpol","Amlodipine Besylate","Nexium","Singulair","Plavix","Amoxicillian","Azithromycin"\
                             ,"Limcin-900")
        Tabletcmb.current(0)
        Tabletcmb.grid(row=7,column=1,padx=10,pady=5)

        No_of_Tabletslbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Number Of Tablets",padx=2,bg="#0099cc")
        No_of_Tabletslbl.grid(row=8,column=0,padx=10,pady=5,sticky=W)
        No_of_Tabletstxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=Number_of_Tablets)
        No_of_Tabletstxt.grid(row=8,column=1,padx=10,pady=5,sticky=E)

        HospitalCodelbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Hospital Code",padx=2,bg="#0099cc")
        HospitalCodelbl.grid(row=0,column=2,padx=10,pady=5,sticky=W)
        HospitalCodetxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=25,textvariable=HospitalCode)
        HospitalCodetxt.grid(row=0,column=3,padx=10,pady=5,sticky=E)

        StorageAdvicelbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Storage Advice",padx=2,bg="#0099cc")
        StorageAdvicelbl.grid(row=1,column=2,padx=10,pady=5,sticky=W)

        StorageAdvicecmb=ttk.Combobox(Data_FrameLeft,textvariable=StorageAdvice,width=23,state="readonly",font=("arial",12,"bold"))
        StorageAdvicecmb['values']=("","Under room temperature","below 5*C","below 0*C","Refrigeration")
        StorageAdvicecmb.current(0)
        StorageAdvicecmb.grid(row=1,column=3,padx=10,pady=5,sticky=E)

        Lot_nolbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Lot number",padx=2,bg="#0099cc")
        Lot_nolbl.grid(row=2,column=2,padx=10,pady=5,sticky=W)
        Lot_notxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=25,textvariable=Lot)
        Lot_notxt.grid(row=2,column=3,padx=10,pady=5,sticky=E)

        Issued_Datelbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Date of issue",padx=2,bg="#0099cc")
        Issued_Datelbl.grid(row=3,column=2,padx=10,pady=5,sticky=W)
        Issued_Datetxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=25,textvariable=IssuedDate)
        Issued_Datetxt.grid(row=3,column=3,padx=10,pady=5,sticky=E)

        ExpiryDatelbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Expiry Date",padx=2,bg="#0099cc")
        ExpiryDatelbl.grid(row=4,column=2,padx=10,pady=5,sticky=W)
        ExpiryDatetxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=25,textvariable=ExpiryDate)
        ExpiryDatetxt.grid(row=4,column=3,padx=10,pady=5,sticky=E)

        Dailydoselbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Daily Dosage",padx=2,bg="#0099cc")
        Dailydoselbl.grid(row=5,column=2,padx=10,pady=5,sticky=W)
        Dailydosetxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=25,textvariable=DailyDose)
        Dailydosetxt.grid(row=5,column=3,padx=10,pady=5,sticky=E)

        SideEffectslbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Side Effects",padx=2,bg="#0099cc")
        SideEffectslbl.grid(row=6,column=2,padx=10,pady=5,sticky=W)
        SideEffectstxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=25,textvariable=SideEffects)
        SideEffectstxt.grid(row=6,column=3,padx=10,pady=5,sticky=E)

        MoreInformationlbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="More Information",padx=2,bg="#0099cc")
        MoreInformationlbl.grid(row=7,column=2,padx=10,pady=5,sticky=W)
        MoreInformationtxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=25,textvariable=MoreInformation)
        MoreInformationtxt.grid(row=7,column=3,padx=10,pady=5,sticky=E)

        Medicationlbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Medication",padx=2,bg="#0099cc")
        Medicationlbl.grid(row=8,column=2,padx=10,pady=5,sticky=W)
        Medicationtxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=25,textvariable=Medication)
        Medicationtxt.grid(row=8,column=3,padx=10,pady=5,sticky=E)

        TextPrescription=Text(Data_FrameRight,font=("arial",12,"bold"),width=55,height=12,padx=3,pady=5)
        TextPrescription.grid(row=0,column=0)

        TextPrescriptionData=Text(Data_Framedata,font=("arial",12,"bold"),width=203,height=12)
        TextPrescriptionData.grid(row=1,column=0)

        Prescriptionbtn=Button(Button_Frame,text="Prescription",bg="#ffaab0",activebackground="#fcceb2",font=("arial",15,"bold"),width=22,
                               command=prescriptionfunc)
        Prescriptionbtn.grid(row=0,column=0,padx=15)

        Recieptbtn=Button(Button_Frame,text="Prescription Data",bg="#ffaab0",activebackground="#fcceb2",font=("arial",15,"bold"),width=22,\
                          command=prescriptiondatafunc)
        Recieptbtn.grid(row=0,column=1,padx=15)

        Resetbtn=Button(Button_Frame,text="Reset",bg="#ffaab0",activebackground="#fcceb2",font=("arial",15,"bold"),width=22,command=resetfunc)
        Resetbtn.grid(row=0,column=2,padx=15)

        Deletebtn=Button(Button_Frame,text="Delete",bg="#ffaab0",activebackground="#fcceb2",font=("arial",15,"bold"),width=22,command=deletefunc)
        Deletebtn.grid(row=0,column=3,padx=15)

        Exitbtn=Button(Button_Frame,text="Exit",bg="#ffaab0",activebackground="#fcceb2",font=("arial",15,"bold"),width=22,command=exitbtn)
        Exitbtn.grid(row=0,column=4,padx=15)

        prescriptiondatarow=Label(Data_Framedata,bg="white",font=("arial",12,"bold"),text="Date\tReference ID\tPatient Name\tDate of Birth\tNHS No.\
\t\tTablet   \tNo. of Tablets\tIssue Date\tExpiry Date\tDaily Dosage\t\tStorage Advice\t\t") #Labels
        prescriptiondatarow.grid(row=0,column=0,sticky=W)

class Doctor():
    def __init__(self,root):
        self.root=root
        self.root.title("Doctor Management System")
        self.root.geometry("1700x900+0+0")
        self.root.configure(background="black")

        Date_of_Registration=StringVar()
        Date_of_Registration.set(time.strftime("%d/%m/%y"))
        DrId=StringVar()
        DrName=StringVar()
        DateofBirth=StringVar()
        Spes=StringVar()
        GovtPri=StringVar()
        Surgeries=StringVar()
        Experiences=StringVar()
        Nurses=StringVar()
        DrMobile=StringVar()
        PtName=StringVar()
        Apptime=StringVar()
        PtAge=StringVar()
        PatientAddress=StringVar()
        PtMobile=StringVar()
        Disease=StringVar()
        Case=StringVar()
        BenefitCard=StringVar()

        def exitbtn():#Exit
            exitbtn=tkinter.messagebox.askyesno("Doctor Management System","Are you sure you want to exit?")#On clicking the exit button,
        #this message will occur

            if exitbtn>0:
                root.destroy()
            return

        def resetbtn():#Reset
            DrId.set("")
            DrName.set("")
            DateofBirth.set("")
            Spes.set("")
            GovtPri.set("")
            Surgeries.set("")
            Experiences.set("")
            Nurses.set("")
            DrMobile.set("")
            PtName.set("")
            Apptime.set("")
            PtAge.set("")
            PatientAddress.set("")
            PtMobile.set("")
            Disease.set("")
            Case.set("")
            BenefitCard.set("")
            TextPrescription.delete("1.0",END)
            return
        
        def deletefunc():#This will delete all the data stored
            DrId.set("")
            DrName.set("")
            DateofBirth.set("")
            Spes.set("")
            GovtPri.set("")
            Surgeries.set("")
            Experiences.set("")
            Nurses.set("")
            DrMobile.set("")
            PtName.set("")
            Apptime.set("")
            PtAge.set("")
            PatientAddress.set("")
            PtMobile.set("")
            Disease.set("")
            Case.set("")
            BenefitCard.set("")
            TextPrescription.delete("1.0",END)
            TextPrescriptionData.delete("1.0",END)
            return
        def Patient_idFunc():
            ranumber=random.randint(100000,999999)
            randomnumber=str(ranumber)
            DrId.set(randomnumber)
            
        def prescriptiondatafunc():#This will show the details entered
            Patient_idFunc()
            TextPrescriptionData.insert(END,Date_of_Registration.get()+"\t"+DrId.get()+"\t"+DrName.get()+"\t\t"+Spes.get()+"\t\t"+GovtPri.get()+"\t\t"+\
                                        Surgeries.get()+"\t\t"+Experiences.get()+"\t\t"+Nurses.get()+"\t\t"+DrMobile.get()+"\t\t"+PtName.get()+"\t\t"+\
                                        Case.get()+"\t\t"+PtAge.get()+"   "+Apptime.get()+"\n")
            return
        def prescriptionfunc():
            TextPrescription.insert(END,"Date: \t\t"+Date_of_Registration.get()+"\n")
            TextPrescription.insert(END,"Patient Name: \t\t"+PtName.get()+"\n")
            TextPrescription.insert(END,"Appointment Time: \t\t"+Apptime.get()+"\n")
            TextPrescription.insert(END,"Age: \t\t"+PtAge.get()+"\n")
            TextPrescription.insert(END,"Address: \t\t"+PatientAddress.get()+"\n")
            TextPrescription.insert(END,"Disease: \t\t"+Disease.get()+"\n")
            TextPrescription.insert(END,"Case: \t\t"+Case.get()+"\n")
            TextPrescription.insert(END,"Benefit Card: \t\t"+BenefitCard.get()+"\n")
            TextPrescription.insert(END,"To meet: \t\tDr."+DrName.get()+"\n")
            TextPrescription.insert(END,"Dr. Mobile No.: \t\t"+DrMobile.get()+"\n")
            return
        
        

        title=Label(self.root,text="Doctor Management System",font=("arial",42,"bold"),bd=5,relief=GROOVE,bg="#b7d8d6",fg="black")
        title.pack(side=TOP,fill=X)

        Manage_Frame=Frame(self.root,width=1510,height=400,bd=5,relief=RIDGE,bg="#789e9e")
        Manage_Frame.place(x=10,y=80)

        Buttons_Frame=Frame(self.root,width=1510,height=55,bd=4,relief=RIDGE,bg="#eef3db")
        Buttons_Frame.place(x=10,y=460)

        Data_Frame=Frame(self.root,width=1510,height=270,bd=4,relief=RIDGE,bg="#eef3db")
        Data_Frame.place(x=10,y=510)

        Data_FrameLeft=LabelFrame(Manage_Frame,width=1050,text="General Information",font=("arial",20,"italic bold"),height=390,bd=7,pady=1, relief=RIDGE,\
                                  bg="#789e9e")
        Data_FrameLeft.pack(side=LEFT)

        Data_Framedata=LabelFrame(Data_Frame,width=1050,text="Doctor's Details",font=("arial",12,"italic bold"),height=390,bd=7,\
                                  relief=RIDGE,bg="#b7d8d6")
        Data_Framedata.pack(side=RIGHT)

        Data_FrameRight=LabelFrame(Manage_Frame,width=1050,text="Patient's Information",font=("arial",12,"italic bold"),height=390,bd=7,relief=RIDGE,\
                                   bg="#789e9e")
        Data_FrameRight.pack(side=RIGHT)

        #Labels and entries

        DrIdlbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Doctor ID",bg="#789e9e")
        DrIdlbl.grid(row=0,column=0,padx=10,pady=5,sticky=W)
        DrIdtxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,state=DISABLED,textvariable=DrId)
        DrIdtxt.grid(row=0,column=1,padx=10,pady=5,sticky=E)

        DrNamelbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Doctor Name",bg="#789e9e")
        DrNamelbl.grid(row=1,column=0,padx=10,pady=5,sticky=W)
        DrNametxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=DrName)
        DrNametxt.grid(row=1,column=1,padx=10,pady=5,sticky=E)

        Dateofbirthlbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Date of Birth",bg="#789e9e")
        Dateofbirthlbl.grid(row=2,column=0,padx=10,pady=5,sticky=W)
        Dateofbirthtxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=DateofBirth)
        Dateofbirthtxt.grid(row=2,column=1,padx=10,pady=5,sticky=E)


        Speslbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Specialisation",bg="#789e9e")
        Speslbl.grid(row=3,column=0,padx=10,pady=5,sticky=W)
        Spestxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=Spes)
        Spestxt.grid(row=3,column=1,padx=10,pady=5,sticky=E)

        GovtPrilbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Govt./Private",bg="#789e9e")
        GovtPrilbl.grid(row=4,column=0,padx=10,pady=5,sticky=W)
        GovtPricmb=ttk.Combobox(Data_FrameLeft,textvariable=GovtPri,width=25,state="readonly",font=("arial",12,"bold"))
        GovtPricmb['values']=("","Government","Private")
        GovtPricmb.current(0)
        GovtPricmb.grid(row=4,column=1,padx=10,pady=5,sticky=E)

        Surgerieslbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Surgeries",bg="#789e9e")
        Surgerieslbl.grid(row=5,column=0,padx=10,pady=5,sticky=W)
        Surgeriestxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=Surgeries)
        Surgeriestxt.grid(row=5,column=1,padx=10,pady=5,sticky=E)

        Experiencelbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Experience",bg="#789e9e")
        Experiencelbl.grid(row=6,column=0,padx=10,pady=5,sticky=W)
        Experiencetxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=Experiences)
        Experiencetxt.grid(row=6,column=1,padx=10,pady=5,sticky=E)

        Nurseslbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Nurses under the Doctor",bg="#789e9e")
        Nurseslbl.grid(row=7,column=0,padx=10,pady=5,sticky=W)
        Nursestxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=Nurses)
        Nursestxt.grid(row=7,column=1,padx=10,pady=5,sticky=E)

        DrMobilelbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Doctor's Mobile No.",bg="#789e9e")
        DrMobilelbl.grid(row=8,column=0,padx=10,pady=5,sticky=W)
        DrMobiletxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=DrMobile)
        DrMobiletxt.grid(row=8,column=1,padx=10,pady=5,sticky=E)

        Datelbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Date",padx=2,bg="#789e9e")
        Datelbl.grid(row=0,column=2,padx=10,pady=5,sticky=W)
        Datetxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=Date_of_Registration)
        Datetxt.grid(row=0,column=3,padx=10,pady=5,sticky=E)

        PtNamelbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Patient Name",padx=2,bg="#789e9e")
        PtNamelbl.grid(row=1,column=2,padx=10,pady=5,sticky=W)
        PtNametxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=PtName)
        PtNametxt.grid(row=1,column=3,padx=10,pady=5,sticky=E)

        Apptimelbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Appointment Time",padx=2,bg="#789e9e")
        Apptimelbl.grid(row=2,column=2,padx=10,pady=5,sticky=W)
        Apptimetxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=Apptime)
        Apptimetxt.grid(row=2,column=3,padx=10,pady=5,sticky=E)

        PtAgelbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Patient Age",padx=2,bg="#789e9e")
        PtAgelbl.grid(row=3,column=2,padx=10,pady=5,sticky=W)
        PtAgetxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=PtAge)
        PtAgetxt.grid(row=3,column=3,padx=10,pady=5,sticky=E)

        PtAddresslbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Patient Address",padx=2,bg="#789e9e")
        PtAddresslbl.grid(row=4,column=2,padx=10,pady=5,sticky=W)
        PtAddresstxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=PatientAddress)
        PtAddresstxt.grid(row=4,column=3,padx=10,pady=5,sticky=E)

        PtMobilelbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Patient Mobile No.",padx=2,bg="#789e9e")
        PtMobilelbl.grid(row=5,column=2,padx=10,pady=5,sticky=W)
        PtMobiletxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=PtMobile)
        PtMobiletxt.grid(row=5,column=3,padx=10,pady=5,sticky=E)

        Diseaselbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Disease",padx=2,bg="#789e9e")
        Diseaselbl.grid(row=6,column=2,padx=10,pady=5,sticky=W)
        Diseasetxt=Entry(Data_FrameLeft,font=("arial",12,"bold"),width=27,textvariable=Disease)
        Diseasetxt.grid(row=6,column=3,padx=10,pady=5,sticky=E)

        Caselbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Case",padx=2,bg="#789e9e")
        Caselbl.grid(row=7,column=2,padx=10,pady=5,sticky=W)
        Casecmb=ttk.Combobox(Data_FrameLeft,textvariable=Case,width=25,state="readonly",font=("arial",12,"bold"))
        Casecmb['values']=("","New Case","Old Case")
        Casecmb.current(0)
        Casecmb.grid(row=7,column=3,padx=10,pady=5,sticky=E)

        BenefitCardlbl=Label(Data_FrameLeft,font=("arial",12,"bold"),width=20,text="Benefit Card",padx=10,bg="#789e9e")
        BenefitCardlbl.grid(row=8,column=2,padx=10,pady=5,sticky=W)
        BenefitCardcmb=ttk.Combobox(Data_FrameLeft,textvariable=BenefitCard,width=25,state="readonly",font=("arial",12,"bold"))
        BenefitCardcmb['values']=("","Ayushman Card","Army/Navy/AirForce Card","Health Insurance","Senior Citizen")
        BenefitCardcmb.current(0)
        BenefitCardcmb.grid(row=8,column=3,padx=10,sticky=E)

        TextPrescription=Text(Data_FrameRight,font=("arial",12,"bold"),width=1050,height=17,padx=3,pady=5)
        TextPrescription.grid(row=0,column=0)
        TextPrescriptionData=Text(Data_Framedata,font=("arial",12,"bold"),width=203,height=12)
        TextPrescriptionData.grid(row=1,column=0)

        Prescriptionbtn=Button(Buttons_Frame,text="Patient's Information",bg="#fe615a",activebackground="#cc6686",font=("arial",15,"bold"),width=23,\
                               command=prescriptionfunc)
        Prescriptionbtn.grid(row=0,column=0,padx=15)

        DoctorDetailbtn=Button(Buttons_Frame,text="Doctor Details",bg="#fe615a",activebackground="#cc6686",font=("arial",15,"bold"),width=23,\
                               command=prescriptiondatafunc)
        DoctorDetailbtn.grid(row=0,column=1,padx=15)

        Resetbtn=Button(Buttons_Frame,text="Reset",bg="#fe615a",activebackground="#cc6686",font=("arial",15,"bold"),width=23,command=resetbtn)
        Resetbtn.grid(row=0,column=2,padx=15)

        Deletebtn=Button(Buttons_Frame,text="Delete",bg="#fe615a",activebackground="#cc6686",font=("arial",15,"bold"),width=23,command=deletefunc)
        Deletebtn.grid(row=0,column=3,padx=15)

        Exitbtn=Button(Buttons_Frame,text="Exit",bg="#fe615a",activebackground="#cc6686",font=("arial",15,"bold"),width=23,command=exitbtn)
        Exitbtn.grid(row=0,column=4,padx=15)

        Prescriptiondatarow=Label(Data_Framedata,bg="white",font=("arial",12,"bold"),
                                  text="Date    Doctor Id     Doctor Name       Specialisation\tGovt/Private\tSurgeries\tExperience\tNurses\t \
Doctor Mobile Number Patient Name  \tCase\tPatient Age    Appt.")
        Prescriptiondatarow.grid(row=0,column=0,sticky=W)




if __name__=="__main__":
    main()
#Calling the function
