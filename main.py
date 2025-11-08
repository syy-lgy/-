import kivy
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.popup import Popup
from kivy.uix.textinput import TextInput
from kivy.clock import Clock
from kivy.core.window import Window
import random

class BlessingApp(App):
    def __init__(self):
        super().__init__()
        self.popups = []
        self.blessings = [
            "新年快乐！愿您身体健康！",
            "春节快乐！愿您工作顺利！", 
            "圣诞快乐！愿您阖家欢乐！",
            "中秋快乐！愿您万事如意！",
            "元宵快乐！愿您心想事成！",
            "祝您天天开心！",
            "愿您前程似锦！",
            "祝您笑口常开！",
            "愿您花开富贵！",
            "祝您事业有成！",
            "愿您好梦成真！",
            "祝您礼物满满！",
            "愿您彩虹相伴！",
            "祝您目标达成！",
            "愿您向阳而生！",
            "祝您快乐无边！",
            "愿您美丽如花！",
            "祝您创意无限！",
            "愿您如鱼得水！",
            "祝您歌声嘹亮！",
            "愿您生机勃勃！",
            "祝您精彩纷呈！",
            "愿您桃花朵朵！",
            "祝您欢声笑语！",
            "愿您花香满径！",
            "祝您喜事连连！",
            "愿您星光璀璨！",
            "祝您轻松愉快！",
            "愿您月圆人圆！",
            "祝您惊喜不断！",
            "愿您七彩人生！",
            "祝您百发百中！",
            "愿您阳光灿烂！",
            "祝您马戏精彩！",
            "愿您芬芳四溢！",
            "祝您艺术人生！",
            "愿您波澜壮阔！",
            "祝您音乐动听！",
            "愿您绿意盎然！",
            "祝您戏如人生！",
            "愿您春意盎然！",
            "祝您热闹非凡！",
            "愿您花团锦簇！",
            "祝您庆祝不停！",
            "愿您闪闪发光！",
            "祝您飘飘欲仙！",
            "愿您夜夜好梦！",
            "祝您礼品丰厚！",
            "愿您多彩生活！",
            "祝您箭无虚发！",
            "愿您向日葵般！",
            "祝您嘉年华会！",
            "愿您玫瑰人生！",
            "祝您画笔生花！",
            "愿您乘风破浪！",
            "祝您天籁之音！",
            "愿您枝繁叶茂！",
            "祝您人生如戏！",
            "愿您樱花飞舞！",
            "祝您狂欢不止！",
            "愿您百花齐放！",
            "祝您节日快乐！",
            "愿您群星闪耀！",
            "祝您气球满天！",
            "愿您月亮女神！",
            "祝您礼物如山！",
            "愿您彩虹桥梁！",
            "祝您神射手座！",
            "愿您太阳花开！",
            "祝您大马戏团！",
            "愿您花仙子舞！",
            "祝您调色板丰！",
            "愿您大海无边！",
            "祝您交响乐章！",
            "愿您森林王国！",
            "祝您戏剧人生！",
            "愿您花开不败！",
            "祝您欢乐无穷！",
            "愿您花香袭人！",
            "祝您庆典盛大！",
            "愿您星辰大海！",
            "祝您轻盈如燕！",
            "愿您月光如水！",
            "祝您宝藏满满！",
            "愿您七色光芒！",
            "祝您弹无虚发！",
            "愿您金色年华！",
            "祝您盛大演出！",
            "愿您花开富贵！",
            "祝您妙笔生花！",
            "愿您波涛汹涌！",
            "祝您余音绕梁！",
            "愿您生命之树！",
            "祝您精彩演出！",
            "愿您春暖花开！",
            "祝您欢声雷动！",
            "愿您花好月圆！",
            "祝您载歌载舞！",
            "愿您光芒万丈！",
            "祝您心情飞扬！",
            "愿您皓月当空！",
            "祝您收获满满！",
            "愿您绚烂多彩！",
            "祝您一击即中！",
            "愿您向阳花开！",
            "祝您精彩绝伦！"
        ]
        
    def build(self):
        Window.bind(on_request_close=self.on_request_close)
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(Label(text='节日祝福程序', font_size=20))
        Clock.schedule_once(self.start_popups, 1)
        return layout
        
    def on_request_close(self, *args):
        return True
        
    def start_popups(self, dt):
        for i in range(100):
            Clock.schedule_once(lambda dt, idx=i: self.create_popup(idx), i * 0.1)
        Clock.schedule_once(self.show_control, 12)
        
    def create_popup(self, index):
        blessing = self.blessings[index % len(self.blessings)]
        
        content = BoxLayout(orientation='vertical', padding=10, spacing=10)
        content.add_widget(Label(text=blessing, text_size=(200, None), halign='center'))
        
        btn = Button(text='关闭', size_hint_y=None, height=40)
        btn.bind(on_press=lambda x: None)
        content.add_widget(btn)
        
        width = random.uniform(0.25, 0.6)
        height = random.uniform(0.2, 0.5)
        pos_x = random.uniform(0, 1 - width)
        pos_y = random.uniform(0, 1 - height)
        
        popup = Popup(title=f'祝福 #{index+1}', content=content, 
                     size_hint=(width, height), pos_hint={'x': pos_x, 'y': pos_y}, auto_dismiss=False)
        popup.open()
        self.popups.append(popup)
        
    def show_control(self, dt):
        content = BoxLayout(orientation='vertical', padding=20, spacing=10)
        content.add_widget(Label(text='输入1关闭所有弹窗:', font_size=14))
        
        self.text_input = TextInput(multiline=False, size_hint_y=None, height=40)
        content.add_widget(self.text_input)
        
        btn = Button(text='确定', size_hint_y=None, height=40)
        btn.bind(on_press=self.check_input)
        content.add_widget(btn)
        
        self.control_popup = Popup(title='控制面板', content=content,
                                  size_hint=(0.9, 0.6), auto_dismiss=False)
        self.control_popup.open()
        
    def check_input(self, instance):
        user_input = self.text_input.text.strip()
        if user_input == "1":
            self.close_all()
        else:
            self.restart_program()
            
    def close_all(self):
        for popup in self.popups:
            popup.dismiss()
        self.control_popup.dismiss()
        App.get_running_app().stop()
        
    def restart_program(self):
        for popup in self.popups:
            popup.dismiss()
        self.control_popup.dismiss()
        self.popups.clear()
        Clock.schedule_once(self.start_popups, 0.5)

if __name__ == '__main__':
    BlessingApp().run()