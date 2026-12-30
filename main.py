"""
========================================
   🧮 دیاوا (ماشین حساب) — نسخه شیک
   ─────────────────────────
   سازنده: DAUOVI Studio
   نسخه: 3.0.0
   © 2025 DAUOVI — تمام حقوق محفوظ است
========================================
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
import math

Window.clearcolor = get_color_from_hex("#0B132B")


class RoundButton(Button):
    """دکمه گردگوشه شیک"""
    def __init__(self, bg_color="#2A3B5C", fg_color="#FFFFFF", **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ""
        self.background_color = (0, 0, 0, 0)
        self.color = get_color_from_hex(fg_color)
        self.bold = True
        self.bg_hex = bg_color
        self.bind(pos=self.update_canvas, size=self.update_canvas)

    def update_canvas(self, *args):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(*get_color_from_hex(self.bg_hex))
            RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(14)])


class DisplayBox(BoxLayout):
    """کادر نمایشگر شیک"""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            Color(*get_color_from_hex("#1C2541"))
            self.rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(18)])
        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


class DiavaCalculator(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = dp(14)
        self.spacing = dp(10)
        self.expression = ""
        self.just_evaluated = False

        header = BoxLayout(size_hint_y=0.11, spacing=dp(8))
        logo = Image(source="icon.png", size_hint=(0.22, 1))
        header.add_widget(logo)

        title = Label(text="دیاوا", font_size="24sp",
                      color=get_color_from_hex("#F5B301"), bold=True,
                      halign="left", valign="middle")
        title.bind(size=title.setter("text_size"))
        header.add_widget(title)

        badge = Label(text="DAUOVI Studio", font_size="11sp",
                      color=get_color_from_hex("#6B7280"),
                      halign="right", valign="middle")
        badge.bind(size=badge.setter("text_size"))
        header.add_widget(badge)
        self.add_widget(header)

        disp_box = DisplayBox(size_hint_y=0.17)
        self.display = Label(text="0", font_size="44sp",
                             color=(1, 1, 1, 1), bold=True,
                             halign="right", valign="middle",
                             padding=(dp(20), 0))
        self.display.bind(size=self.display.setter("text_size"))
        disp_box.add_widget(self.display)
        self.add_widget(disp_box)

        adv = GridLayout(cols=5, spacing=dp(6), size_hint_y=0.11)
        adv_buttons = [
            ("√", self.sqrt), ("x²", self.pow2), ("sin", self.sin),
            ("cos", self.cos), ("tan", self.tan), ("log", self.log),
            ("!", self.fact), ("C", self.clear),
            ("(", lambda: self.press("(")), (")", lambda: self.press(")")),
        ]
        for text, cmd in adv_buttons:
            bg = "#D9534F" if text == "C" else "#3A506B"
            btn = RoundButton(text=text, font_size="15sp",
                              bg_color=bg, fg_color="#F5B301")
            btn.bind(on_press=lambda b, c=cmd: c())
            adv.add_widget(btn)
        self.add_widget(adv)

        main_grid = GridLayout(cols=4, spacing=dp(8), size_hint_y=0.56)
        buttons = [
            "7", "8", "9", "÷", "4", "5", "6", "×",
            "1", "2", "3", "-", "0", ".", "%", "+",
        ]
        for text in buttons:
            is_op = text in "÷×-+%"
            bg = "#3A506B" if is_op else "#2A3B5C"
            fg = "#F5B301" if is_op else "#FFFFFF"
            btn = RoundButton(text=text, font_size="26sp",
                              bg_color=bg, fg_color=fg)
            btn.bind(on_press=lambda b, t=text: self.press(t))
            main_grid.add_widget(btn)
        self.add_widget(main_grid)

        equal_btn = RoundButton(text="=", font_size="30sp",
                                bg_color="#F5B301", fg_color="#0B132B",
                                size_hint_y=0.09)
        equal_btn.bind(on_press=lambda b: self.equals())
        self.add_widget(equal_btn)

        footer = Label(text="© 2025 DAUOVI — تمام حقوق محفوظ است",
                       font_size="11sp", color=get_color_from_hex("#6B7280"),
                       size_hint_y=0.04)
        self.add_widget(footer)

    def update_display(self):
        self.display.text = self.expression if self.expression else "0"

    def press(self, key):
        if self.just_evaluated:
            if key in "0123456789.(":
                self.expression = key
            elif key in "+-×÷)%":
                self.expression += key
            self.just_evaluated = False
        else:
            self.expression += key
        self.update_display()

    def clear(self):
        self.expression = ""
        self.just_evaluated = False
        self.update_display()

    def equals(self):
        if not self.expression:
            return
        try:
            expr = self.expression.replace("÷", "/").replace("×", "*")
            # محدودسازی eval برای جلوگیری از اجرای نامعتبر کد
            allowed = {"__builtins__": None}
            result = eval(expr, allowed, {})
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            self.expression = str(result)
            self.just_evaluated = True
        except Exception:
            self.expression = "خطا"
            self.just_evaluated = True
        self.update_display()

    def _unary(self, op):
        try:
            val = float(self.expression) if self.expression else 0.0
            if op == "sqrt":
                if val < 0: raise ValueError
                res = math.sqrt(val)
            elif op == "pow2":
                res = val ** 2
            elif op == "sin":
                res = math.sin(math.radians(val))
            elif op == "cos":
                res = math.cos(math.radians(val))
            elif op == "tan":
                res = math.tan(math.radians(val))
            elif op == "log":
                if val <= 0: raise ValueError
                res = math.log10(val)
            elif op == "fact":
                if val < 0 or not val.is_integer() or val > 170:
                    raise ValueError
                res = math.factorial(int(val))
            else:
                return
            if isinstance(res, float) and res.is_integer():
                res = int(res)
            self.expression = str(res)
            self.just_evaluated = True
        except Exception:
            self.expression = "خطا"
            self.just_evaluated = True
        self.update_display()

    def sqrt(self): self._unary("sqrt")
    def pow2(self): self._unary("pow2")
    def sin(self): self._unary("sin")
    def cos(self): self._unary("cos")
    def tan(self): self._unary("tan")
    def log(self): self._unary("log")
    def fact(self): self._unary("fact")


class DiavaApp(App):
    def build(self):
        self.title = "دیاوا"
        return DiavaCalculator()


if __name__ == "__main__":
    DiavaApp().run()
