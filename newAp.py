import kivy
from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout


class miniApp(GridLayout):
    def __init__(self, **kwargs):
        super(miniApp, self).__init__()
        self.cols = 2
        self.add_widget(Label(text = 'Employee First Name'))
        self.s_fname = TextInput()
        self.add_widget(self.s_fname)
        self.add_widget(Label(text='Employee Last Name'))
        self.s_lname = TextInput()
        self.add_widget(self.s_lname)

        self.add_widget(Label(text='Employee Gender'))
        self.s_gender = TextInput()
        self.add_widget(self.s_gender)
        self.add_widget(Label(text='Employee Age'))
        self.s_age = TextInput()
        self.add_widget(self.s_age)

        self.add_widget(Label(text='Employee salary'))
        self.s_salary = TextInput()
        self.add_widget(self.s_salary)

        self.press = Button(text = 'Click me')
        self.press.bind(on_press = self.click_me)
        self.add_widget(self.press)
        "it stores all the information"
    def click_me(self, instance):
        print("First name of Employee is: " + self.s_fname.text)
        print("Last Name of Employee is: " + self.s_lname.text)
        print("Last Name of Employee is: " + self.s_age.text)
        print("The Gender of Employee is: " + self.s_gender.text)
        print("The Salary of Employee is: " + self.s_salary.text)


class EmployeeApp(App):
    def build(self):
        return miniApp()
if __name__ == "__main__":
    EmployeeApp().run()






