import pycountry
from PIL import Image
from mydb import Database
from myapi import API
from tkinter import messagebox, Label, Entry, Button, Text, END


img = Image.open('resources/logo8.png')
img = img.resize((200, 200), Image.Resampling.LANCZOS)  # 300x300 pixels
img.save('resources/logo_resized.png')


from tkinter import *

# class NLPApp:
#     def __init__(self):
        
#         #create db object
#         self.dbo = Database()
#         self.apio = API()
        
#         # Clean up any blank entries when app starts
#         self.dbo.clean_blank_entries()
        
#         # self.root = Tk()
#         # self.root.title('NLPApp')
#         # self.root.iconbitmap('resources/favicon.ico')
#         # self.root.geometry('350x600')
#         # self.root.configure(bg='#1F2937')  # replaces '#34495E'
#         # # self.root.configure(bg='#34495E')
#         # self.login_gui()
#         # self.root.mainloop()

#         self.root = Tk()
#         self.root.title('NLPApp')
#         # self.root.iconbitmap('resources/favicon.ico')  # Disabled for macOS
#         self.root.geometry('350x600')
#         self.root.configure(bg='#1F2937')

#         self.login_gui()
#         self.root.mainloop()



# class NLPApp:
#     def __init__(self):

#         print("1. Starting NLPApp")

#         self.dbo = Database()
#         print("2. Database initialized")

#         # Temporarily skip API initialization
#         # self.apio = API()

#         # Temporarily skip database cleanup
#         # self.dbo.clean_blank_entries()

#         self.root = Tk()
#         self.root.title('NLPApp')
#         self.root.geometry('350x600')
#         self.root.configure(bg='#1F2937')

#         print("3. Tkinter window created")

#         self.login_gui()
#         print("4. Login GUI created")

#         self.root.mainloop()



class NLPApp:
    def __init__(self):

        print("1. Starting NLPApp")

        self.dbo = Database()
        print("2. Database initialized")

        # Initialize NLP API
        self.apio = API()
        print("3. NLP API initialized")

        self.dbo.clean_blank_entries()

        self.root = Tk()
        self.root.title('NLPApp')
        self.root.geometry('350x600')
        self.root.configure(bg='#1F2937')

        print("4. Tkinter window created")

        self.login_gui()
        print("5. Login GUI created")

        self.root.mainloop()



    def login_gui(self):
        self.clear()
        header_frame = Frame(self.root, bg='#1F2937')
        header_frame.pack(side=TOP, fill=X)

        self.logo_img = PhotoImage(file='resources/logo_resized.png')

        logo_label = Label(header_frame, image=self.logo_img, bg='#1F2937')
        logo_label.pack(side=TOP, pady=(30,30))

        # heading = Label(header_frame, text='NLPApp', bg='#34495E', fg='white')
        # heading.configure(font=('verdana', 24, 'bold'))
        # heading.pack(side=TOP, pady=(5,15))

        # content_frame = Frame(self.root, bg='#34495E')
        # content_frame.pack(fill=BOTH, expand=True)

        label1 = Label(self.root, text='Enter Email', bg='#1F2937', fg='white')
        label1.pack(pady=(10,10))

        self.email_input = Entry(self.root, width=50)
        self.email_input.pack(pady=(5,10), ipady=4)

        label2 = Label(self.root, text='Enter Password', bg='#1F2937', fg='white')
        label2.pack(pady=(10,10))

        self.password_input = Entry(self.root, width=50,show='*')
        self.password_input.pack(pady=(5,10), ipady=4)
        
         # >>> BUTTONS RIGHT BELOW PASSWORD <<<
        login_btn = Button(self.root, text='Login', width=30, height=2, command=self.perform_login)
        login_btn.pack(pady=(10, 10))

        label3 = Label(self.root, text='Not a member?', bg='#1F2937', fg='white')
        label3.pack(pady=(20, 10))

        redirect_btn = Button(self.root, text='Register Now', command=self.register_gui)
        redirect_btn.pack(pady=(10, 10))
        
    def register_gui(self):
        self.clear()  # Clear previous widgets

        # Header frame for logo and heading on registration page
        header_frame = Frame(self.root, bg='#1F2937')
        header_frame.pack(side=TOP, fill=X)

        # Load resized PNG logo for Tkinter
        self.logo_img = PhotoImage(file='resources/logo_resized.png')

        # Logo Label in header frame
        logo_label = Label(header_frame, image=self.logo_img, bg='#1F2937')
        logo_label.pack(side=TOP, pady=(30,30))

        # Heading Label below logo
        # heading = Label(self.root, text='Register', bg='#34495E', fg='white')
        # heading.configure(font=('verdana', 24, 'bold'))
        # heading.pack(side=TOP, pady=(5, 15))

        # Frame for form content
        # content_frame = Frame(self.root, bg='#34495E')
        # content_frame.pack(fill=BOTH, expand=True)

        # Name input
        label0 = Label(self.root, text='Enter Name', bg='#1F2937', fg='white')
        label0.pack(pady=(10, 5))

        self.name_input = Entry(self.root, width=50)
        self.name_input.pack(pady=(5, 10), ipady=4)

        # Email input
        label1 = Label(self.root, text='Enter Email', bg='#1F2937', fg='white')
        label1.pack(pady=(10, 5))

        self.email_input = Entry(self.root, width=50)
        self.email_input.pack(pady=(5, 10), ipady=4)

        # Password input
        label2 = Label(self.root, text='Enter Password', bg='#1F2937', fg='white')
        label2.pack(pady=(10, 5))

        self.password_input = Entry(self.root, width=50, show='*')
        self.password_input.pack(pady=(5, 10), ipady=4)

        # Register button
        register_btn = Button(self.root, text='Register', width=30, height=2, command=self.perform_registration)
        register_btn.pack(pady=(10, 10))

        # Label and redirect button to login page
        label3 = Label(self.root, text='Already a member?')
        label3.pack(pady=(20, 10))

        redirect_btn = Button(self.root, text='Login Now', command=self.login_gui)
        redirect_btn.pack(pady=(10, 10))

    
    def clear(self):
        # clear the existing gui
        for i in self.root.pack_slaves():
            i.destroy()
            
    def perform_registration(self):
        
        # fetch data from the gui
        name = self.name_input.get().strip()  # .strip() removes whitespace
        email = self.email_input.get().strip()
        password = self.password_input.get().strip()
        
        # Validation - check for empty fields
        if not name or not email or not password:
            print("ERROR: All fields are required!")
            # You can also show a messagebox for better user experience
            # from tkinter import messagebox
            messagebox.showerror("Error", "All fields are required!")
            return
        
        # Additional email validation (optional)
        if '@' not in email:
            print("ERROR: Please enter a valid email address!")
            messagebox.showerror("Error", "Please enter a valid email address!")
            return
            
        
        if not name or not email or not password:
            messagebox.showerror("Error", "Please fill in all fields!")
            return
        
        response = self.dbo.add_data(name, email, password)
        
        if response:
            # Successful registration
            messagebox.showinfo("Success", "Registration successful. You can login now")

        # Redirect to login screen and pre-fill email
            self.login_gui()
            # self.email_input.insert(0, email)  # Auto-fill email field
            # self.password_input.focus_set()    # Cursor directly in password box
        else:
            # Duplicate email 
            messagebox.showerror("Error", "Email already exists")
    
    # def perform_login(self):
        
    #     email = self.email_input.get()
    #     password = self.password_input.get()
        
    #     response = self.dbo.search(email, password)
        

        
    #     if response:
    #         messagebox.showinfo('success', 'Login successful')
    #         self.home_gui()
    #     else:
    #         messagebox.showerror('error', 'Incorrect email/password')
    
    
    def perform_login(self):
        # Get and normalize inputs
        email = (self.email_input.get() or "").strip()
        password = (self.password_input.get() or "").strip()

    # Validate empties with specific messages
        if not email and not password:
            messagebox.showerror('Error', 'Email address and password are required')
            return
        if not email:
            messagebox.showerror('Error', 'Email address is required')
            return
        if not password:
            messagebox.showerror('Error', 'Password is required')
            return

        # Proceed only if both present
        try:
            response = self.dbo.search(email, password)
        except Exception as e:
            messagebox.showerror('Error', f'Login failed: {e}')
            return

        if response:
            messagebox.showinfo('Success', 'Login successful')
            self.home_gui()
        else:
            messagebox.showerror('Error', 'Incorrect email/password')
            
    def home_gui(self):
        
        self.clear()
        
        header_frame = Frame(self.root, bg='#1F2937')
        header_frame.pack(side=TOP, fill=X)

        # Load resized PNG logo for Tkinter
        self.logo_img = PhotoImage(file='resources/logo_resized.png')

        # Logo Label in header frame
        logo_label = Label(header_frame, image=self.logo_img, bg='#1F2937')
        logo_label.pack(side=TOP, pady=(30,30))
        
        # heading = Label(self.root, text='NLPApp', bg='#34495E', fg='white')
        # heading.configure(font=('verdana', 24, 'bold'))
        # heading.pack(pady=(30,30))

        
        sentiment_btn = Button(self.root, text='Sentiment Analysis', width=30, height=4, command=self.sentiment_gui)
        sentiment_btn.pack(pady=(10, 10))
        
        ner_btn = Button(self.root, text='Named Entity Recognition', width=30, height=4, command=self.ner_gui)
        ner_btn.pack(pady=(10, 10))
        
        emotion_btn = Button(self.root, text='Language Detection', width=30, height=4, command=self.language_gui)
        emotion_btn.pack(pady=(10, 10))
        
        logout_btn = Button(self.root, text='Logout', command=self.login_gui)
        logout_btn.pack(pady=(10, 10))
        
    def sentiment_gui(self):
        
        # self.clear()
        
        # heading = Label(self.root, text='NLPApp', bg='#1F2937', fg='white')
        # heading.configure(font=('verdana', 24, 'bold'))
        # heading.pack(pady=(30,30))
        
        # heading = Label(self.root, text='Sentiment Analysis', bg='#1F2937', fg='white')
        # heading.configure(font=('verdana', 20))
        # heading.pack(pady=(10,20))
        
        # label1 = Label(self.root, text='Enter the text')
        # label1.pack(pady=(10, 10))
        
        # self.sentiment_input = Entry(self.root, width=50)
        # self.sentiment_input.pack(pady=(5, 10), ipady=4)
        
        # sentiment_btn = Button(self.root, text='Analyze Sentiment', command=self.do_sentiment_analysis)
        # sentiment_btn.pack(pady=(10, 10))
        
        # self.sentiment_result = Label(self.root, text='', bg='#1F2937' , fg='white' )
        # self.sentiment_result.pack(pady=(10, 10))
        # self.sentiment_result.configure(font=('verdana', 16))
        
        # goback_btn = Button(self.root, text='Go Back', command=self.home_gui)
        # goback_btn.pack(pady=(10, 10))
        
        
        
       """GUI screen for NER input and output"""
       self.clear()
       Label(self.root, text='Sentiment Analysis', bg='#1F2937',
              fg='white', font=('Verdana',20)).pack(pady=(30,20))

       Label(self.root, text='Enter text:', bg='#1F2937', fg='white').pack(pady=(10,5))
       self.sentiment_input = Entry(self.root, width=50)
       self.sentiment_input.pack(pady=(0,10), ipady=4)

       Button(self.root, text='Analyze Sentiment', width=20, bg='#2563EB', fg='white',
               command=self.do_sentiment_analysis).pack(pady=(0,10))

       self.sentiment_result = Text(self.root, height=8, width=60, bd=1, relief='solid')
       self.sentiment_result.pack(pady=(0,10))

       Button(self.root, text='Go Back', width=20,
               command=self.home_gui).pack(pady=(10,10))
        
        
        

    def ner_gui(self):
        """GUI screen for NER input and output"""
        self.clear()
        Label(self.root, text='Named Entity Recognition', bg='#1F2937',
              fg='white', font=('Verdana',20)).pack(pady=(30,20))

        Label(self.root, text='Enter text:', bg='#1F2937', fg='white').pack(pady=(10,5))
        self.ner_input = Entry(self.root, width=50)
        self.ner_input.pack(pady=(0,10), ipady=4)

        Button(self.root, text='Analyze NER', width=20, bg='#2563EB', fg='white',
               command=self.do_ner_analysis).pack(pady=(0,10))

        self.ner_result = Text(self.root, height=8, width=60, bd=1, relief='solid')
        self.ner_result.pack(pady=(0,10))

        Button(self.root, text='Go Back', width=20,
               command=self.home_gui).pack(pady=(10,10))


    def language_gui(self):
        """GUI screen for Language Detection input and output"""
        self.clear()
        Label(self.root, text='Language Detection', bg='#1F2937',
              fg='white', font=('Verdana',20)).pack(pady=(30,20))

        Label(self.root, text='Enter text:', bg='#1F2937', fg='white').pack(pady=(10,5))
        self.language_input = Entry(self.root, width=50)
        self.language_input.pack(pady=(0,10), ipady=4)

        Button(self.root, text='Detect Language', width=20, bg='#2563EB', fg='white',
               command=self.do_language_detection).pack(pady=(0,10))

        self.language_result = Text(self.root, height=6, width=60, bd=1, relief='solid')
        self.language_result.pack(pady=(0,10))

        Button(self.root, text='Go Back', width=20,
               command=self.home_gui).pack(pady=(10,10))
    
    


    def do_sentiment_analysis(self):
        text = self.sentiment_input.get().strip()
        if not text:
            messagebox.showerror("Error", "Please enter text to analyze")
            return

        try:
            result = self.apio.sentiment_analysis(text)
            if "error" in result:
                messagebox.showerror("API Error", f"Analysis failed: {result['error']}")
                return

            # Debug print
            print("API Response:", result)

            # Format the response
            txt = ''
            if 'scored_labels' in result:
                for item in result['scored_labels']:
                    txt += f"{item['label']} -> {item['score']:.4f}\n"
            elif 'sentiment' in result:
                for k, v in result['sentiment'].items():
                    txt += f"{k} -> {v:.4f}\n"
            elif 'label' in result and 'score' in result:
                txt = f"{result['label']} -> {result['score']:.4f}\n"
            else:
                txt = str(result)

            print("Formatted result:\n", txt)

            # Display in the Text widget
            self.sentiment_result.delete('1.0', END)
            self.sentiment_result.insert(END, txt)

        except Exception as e:
            messagebox.showerror("Error", f"Analysis failed: {e}")
            print(f"Exception details: {e}")



    def do_ner_analysis(self):
        text = self.ner_input.get().strip()
        if not text:
            messagebox.showerror("Error", "Please enter text to analyze")
            return

        result = self.apio.ner(text)
        if isinstance(result, dict) and "error" in result:
            messagebox.showerror("API Error", result["error"])
            return

        self.ner_result.delete("1.0", END)
        formatted = self.format_ner_result(result)
        self.ner_result.insert(END, formatted)


    def format_ner_result(self, result):
        """
        Formats spaCy NER results using 'start' and 'end' keys.
        """
        try:
            lines = []
            entities = result.get("entities", [])
            if not entities:
                return "No named entities found."

            for ent in entities:
                text  = ent["text"]
                label = ent["label"]
                start = ent["start"]
                end   = ent["end"]
                lines.append(f"{text}  →  {label}  [{start}:{end}]")

            return "\n".join(lines)

        except Exception as e:
            return f"Error formatting NER result: {e}"


    def do_language_detection(self):
        text = self.language_input.get().strip()
        if not text:
            messagebox.showerror("Error", "Please enter text to analyze")
            return

        try:
            result = self.apio.language_detection(text)
            if isinstance(result, dict) and "error" in result:
                messagebox.showerror("API Error", result["error"])
                return

            # Format response
            txt = ""
            # prompt-based Llama version returns {'language': ...}
            if "language" in result:
                txt = f"Detected Language: {result['language']}"
            # fallback if model returns list of languages
            elif "languages" in result:
                for lang in result["languages"]:
                    conf = lang.get("confidence", 0)
                    txt += f"{lang.get('language','')}  →  {conf:.2f}\n"
            else:
                txt = str(result)

            # Display in Text widget
            self.language_result.delete("1.0", END)
            self.language_result.insert(END, txt)

        except Exception as e:
            messagebox.showerror("Error", f"Language Detection failed: {e}")
            
    def format_language_result(self, result):
        lines = []
        for item in result.get("languages", []):
            code = item["language"]
            confidence = item["confidence"]
            try:
                name = pycountry.languages.get(alpha_2=code).name
            except:
                name = code
            lines.append(f"{name} ({code}) → {confidence:.2f}")
        return "\n".join(lines) if lines else "No languages detected."

        






nlp = NLPApp()
