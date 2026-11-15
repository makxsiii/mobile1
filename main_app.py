from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.textinput import TextInput
from instructions import *
from ruffier import *
from seconds import *
from kivy.core.window import Window

seagreen_color_window = '#61ffb6'
Window.clearcolor = seagreen_color_window
scgr_color_btn = '#80ff82'

class FirstScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        lab = Label(text=txt_instruction, markup = True, size_hint=(.9, .9), pos_hint={'center_x': 0.5, 'center_y': 0.5}, halign='left')
        nametxt = '[color=#000000]' + 'Введите имя:' + '[/color]'
        agetxt = '[color=#000000]' + 'Введите возраст:' + '[/color]'
        name = Label(text=nametxt, markup = True, pos_hint={'center_x': 0.5, 'center_y': 0.5})
        age = Label(text=agetxt, markup = True, pos_hint={'center_x': 0.5, 'center_y': 0.5})
        
        self.tiname = TextInput(text='', multiline=False)
        self.tiage = TextInput(text='', multiline=False)  # Убрали global, сделали свойством класса
        
        self.btn = Button(text='Начать', size_hint=(.2, .2), pos_hint={'center_x': 0.5, 'center_y': 0.5}, halign='center')
        self.btn.background_color = scgr_color_btn
        self.btn.on_press = self.next
        
        vl = BoxLayout(orientation='vertical')
        hl1 = BoxLayout(size_hint=(0.8, None), height='30sp')
        hl2 = BoxLayout(size_hint=(0.8, None), height='30sp')
        
        hl1.add_widget(name)
        hl1.add_widget(self.tiname)
        hl2.add_widget(age)
        hl2.add_widget(self.tiage)
        
        vl.add_widget(lab)
        vl.add_widget(hl1)
        vl.add_widget(hl2)
        vl.add_widget(self.btn)
        self.add_widget(vl)

    def next(self):
        try:
            self.manager.age = int(self.tiage.text)
            self.manager.name = self.tiname.text
            self.manager.current = 'second'
        except ValueError:
            print("Ошибка: возраст должен быть числом!")


class SecondScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        lab = Label(text=txt_test1, markup = True, size_hint=(.9, .9), pos_hint={'center_x': 0.5, 'center_y': 0.5}, halign='left')
        restxt = '[color=#000000]' + 'Введите результат:' + '[/color]'
        res = Label(text=restxt, markup = True, pos_hint={'center_x': 0.5, 'center_y': 0.5})
        
        self.next_screen = False
        self.lbl_sec = Seconds(15)
        self.lbl_sec.bind(done=self.sec_finished)
        self.tires = TextInput(text='', multiline=False)
        self.tires.set_disabled(True)
        self.btn = Button(text='Начать', size_hint=(.2, .2), pos_hint={'center_x': 0.5, 'center_y': 0.5}, halign='center')
        self.btn.on_press = self.next
        
        vl = BoxLayout(orientation='vertical')
        hl = BoxLayout(size_hint=(0.8, None), height='30sp')
        hl.add_widget(res)
        hl.add_widget(self.tires)
        vl.add_widget(lab)
        vl.add_widget(hl)
        vl.add_widget(self.btn)
        vl.add_widget(self.lbl_sec)
        self.add_widget(vl)

    def sec_finished(self, *args):
        self.next_screen = True
        self.tires.set_disabled(False)
        self.btn.set_disabled(False)
        self.btn.text = 'Продолжить'

    def next(self):
        if not self.next_screen:
            self.btn.set_disabled(True)
            self.lbl_sec.start()
        else:
            self.manager.P1 = int(self.tires.text)
            self.manager.current = 'thirst'

    


class ThirstScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        lab = Label(text=txt_sits, markup = True, size_hint=(.9, .9), pos_hint={'center_x': 0.5, 'center_y': 0.5}, halign='left')
        self.btn = Button(text='Продолжить', size_hint=(.2, .2), pos_hint={'center_x': 0.5, 'center_y': 0.5}, halign='center')
        self.btn.on_press = self.next
        
        vl = BoxLayout(orientation='vertical')
        vl.add_widget(lab)
        vl.add_widget(self.btn)
        self.add_widget(vl)

    def next(self):
        self.manager.current = 'fourth'


class FourthScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        lab = Label(text=txt_test3, markup = True)
        res = Label(text='Результат:', markup = True)
        resrelax = Label(text='Результат после отдыха:')
        self.stage = 0
        self.next_screen = False
        self.lbl_sec = Seconds(15)
        self.lbl_sec.bind(done=self.sec_finished)        
        self.tires1 = TextInput(text='', multiline=False)
        self.tiresrelax = TextInput(text='', multiline=False)
        self.tires1.set_disabled(True)
        self.tiresrelax.set_disabled(True)
        
        self.btn = Button(text='Начать', size_hint=(.2, .2), pos_hint={'center_x': 0.5, 'center_y': 0.5}, halign='center')
        self.btn.on_press = self.next
        
        self.relb = Label(text='Отдыхайте')

        vl = BoxLayout(orientation='vertical')
        hl1 = BoxLayout(size_hint=(0.8, None), height='30sp')
        hl2 = BoxLayout(size_hint=(0.8, None), height='30sp')
        
        hl1.add_widget(res)
        hl1.add_widget(self.tires1)
        hl2.add_widget(resrelax)
        hl2.add_widget(self.tiresrelax)
        
        vl.add_widget(lab)
        vl.add_widget(hl1)
        vl.add_widget(hl2)
        vl.add_widget(self.btn)
        vl.add_widget(self.relb)
        vl.add_widget(self.lbl_sec)
        self.add_widget(vl)

    def sec_finished(self, *args):
        if self.lbl_sec.done:
            if self.stage == 0:
                self.stage = 1
                self.relb.text = 'Отдыхайте'
                self.lbl_sec.restart(30)
                self.tires1.set_disabled(False)
            elif self.stage == 1:
                self.stage = 2
                self.relb.text = 'Считайте пульс'
                self.lbl_sec.restart(15)
            elif self.stage == 2:
                self.tiresrelax.set_disabled(False)
                self.btn.set_disabled(False)
                self.btn.text = 'Завершить'
                self.next_screen = True
    def next(self):
        if not self.next_screen:
            self.btn.set_disabled(True)
            self.lbl_sec.start()
        else:
            self.manager.P2 = int(self.tires1.text)
            self.manager.P3 = int(self.tiresrelax.text)
            self.manager.current = 'fifth'



class FifthScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.lab = Label(text='Расчет...', markup = True, halign='center')
        vl = BoxLayout(orientation='vertical')
        vl.add_widget(self.lab)
        self.add_widget(vl)
    def on_enter(self):
        try:
            P1 = self.manager.P1
            P2 = self.manager.P2
            P3 = self.manager.P3
            age = self.manager.age
            result_text = test(P1, P2, P3, age)
            self.lab.text = result_text
        except Exception as e:
            self.lab.text = f"Ошибка при расчете: {e}"
        


class Check(App):
    def build(self):
        sm = ScreenManager()
        sm.age = 0
        sm.P1 = 0
        sm.P2 = 0
        sm.P3 = 0
        
        sm.add_widget(FirstScreen(name='first'))
        sm.add_widget(SecondScreen(name='second'))
        sm.add_widget(ThirstScreen(name='thirst'))
        sm.add_widget(FourthScreen(name='fourth'))
        sm.add_widget(FifthScreen(name='fifth'))
        return sm

if __name__ == '__main__':
    app = Check()
    app.run()
