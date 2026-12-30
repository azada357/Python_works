#Project: Smartphone System
#For creating a smartphone system first I need to divide into simple tasks.
#1: Turn ON and OFF(Method)
#2: Display the screen (method + attribute)
#3: Connect to Wi-Fi(Method)
#4: Take photos -----> Turn the camera(method)
#5: Install  an application(Method)
#6: Name of the smartphone
#7: Model
#8: color
#9: Battery



class SmartPhone:
    def __init__(self,name,model,color, battery, network, app, storage):
        self.name = name
        self.model = model
        self.color= color
        self.battery  = battery
        self.network = network
        self.app = app
        self.is_on = False
        self.wifi_connected = False
        self.photos_taken = 0
        self.available_storage = storage
        self.installed_apps = []
    def turn_on(self):
        if self.battery > 0:
            if not self.is_on == True:
                self.is_on = True
                print("Your Phone is ON now.")

            else:
                print("Your Phone is already ON")
        else:
            print("Your battery is OFF, Please charge your phone")
    def turn_off(self):
        if self.is_on == True:
            self.is_on = False
            print("Your Phone is OFF now.")
        else:
            print("Your Phone is already OFF")
    def screen_display(self):
        if self.is_on:
            print(f"======={self.name}======")
            print(f"========={self.model}========")
            print(self.battery,"%")
            print("\nApplications:")
            for app in self.installed_apps:
                print(f"{app} \n")


    def connect_WiFi(self, network):
        if self.wifi_connected:
            print("WiFi is already connected")
        else:
            self.wifi_connected = True
        print(f"{self.network} is connected now")

    def camera(self):
        if not self.is_on:
            print("Your Phone is OFF now. please turn on your phone")
        elif self.battery <=0:
            print("Your battery is empty. Please charge your phone")
        else:
            self.photos_taken += 1
            self.battery -= 2
            print("photo is taken successfully")
            print(f"Total photos taken: {self.photos_taken}")
            print(f"Total battery remaining: {self.battery}")
    def install_app(self, app_name, app_size):
        if not self.is_on:
            print("Your Phone is OFF now. please turn on your phone")
        elif app_name in self.installed_apps:
            print("This app is already installed")

        elif app_size > self.available_storage:
            print("Not enough storage for this app")

        else:
            self.installed_apps.append(app_name)
            self.available_storage -= app_size
            print(f"{app_name} installed successfully")
            print(f"Remaining storage: {self.available_storage} GB")

phone1 = SmartPhone('Samsung', 'M10', 'Blackish-Gray',90, "home-WiFi","app_name", 120)
phone1.turn_on()
print(phone1.name)
print(phone1.model)
print(phone1.color)
print(phone1.battery)
print(phone1.is_on)

phone1.connect_WiFi('home-WiFi')
phone1.camera()
phone1.install_app('WhatsApp', 2)
phone1.install_app('Instagram', 3)
phone1.install_app('Telegram', 4)
phone1.screen_display()
phone2= SmartPhone("Samsung","A52","black",85,"home-WiFi","app_name", 160)
phone2.turn_on()
print(phone2.name)
print(phone2.model)
print(phone2.color)
print(phone2.battery)
print(phone2.is_on)
phone2.connect_WiFi('home-WiFi')
phone2.camera()
phone2.install_app('Duolingo', 1)
phone2.install_app('LinkedIn', 1)
phone2.install_app('Telegram', 4)
phone2.screen_display()
#Outputs
# C:\Users\jafar\PycharmProjects\Python_works\.venv\Scripts\python.exe C:\Users\jafar\PycharmProjects\Python_works\A08_objectModel\my_object.py
# Your Phone is ON now.
# Samsung
# M10
# Blackish-Gray
# 90
# True
# home-WiFi is connected now
# photo is taken successfully
# Total photos taken: 1
# Total battery remaining: 88
# WhatsApp installed successfully
# Remaining storage: 118 GB
# Instagram installed successfully
# Remaining storage: 115 GB
# Telegram installed successfully
# Remaining storage: 111 GB
# =======Samsung======
# =========M10========
# 88 %
#
# Applications:
# WhatsApp
#
# Instagram

# Telegram
#
# Your Phone is ON now.
# Samsung
# A52
# black
# 85
# True
# home-WiFi is connected now
# photo is taken successfully
# Total photos taken: 1
# Total battery remaining: 83
# Duolingo installed successfully
# Remaining storage: 159 GB
# LinkedIn installed successfully
# Remaining storage: 158 GB
# Telegram installed successfully
# Remaining storage: 154 GB
# =======Samsung======
# =========A52========
# 83 %
#
# Applications:
# Duolingo
#
# LinkedIn
#
# Telegram
#
#
# Process finished with exit code 0
