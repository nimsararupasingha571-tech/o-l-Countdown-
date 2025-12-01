# countdown_responsive.py
from kivy.app import App
from kivy.clock import Clock
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.metrics import dp
from datetime import datetime

# ====== target date ======
TARGET_DATE = datetime(2026, 2, 12)

KV = """
FloatLayout:
    canvas.before:
        # base dark background
        Color:
            rgba: .07, .03, .18, 1
        Rectangle:
            pos: self.pos
            size: self.size

    # subtle gradient overlay
    canvas.after:
        Color:
            rgba: .18, .06, .28, .35
        Rectangle:
            pos: self.pos
            size: self.size

    # Top text - "u havr only"
    Label:
        id: top_label
        text: "u havr only"
        size_hint: None, None
        size: self.texture_size[0] + dp(20), self.texture_size[1] + dp(10)
        pos_hint: {"center_x": .5, "top": .95}
        halign: "center"
        valign: "middle"
        markup: True
        color: 0.86, 0.78, 0.95, 0.85
        font_size: dp(18)
        canvas.before:
            Color:
                rgba: 1, 1, 1, 0.08
            RoundedRectangle:
                pos: self.pos
                size: self.size
                radius: [12, 12, 12, 12]

    # centered glass card container
    BoxLayout:
        id: glass
        size_hint: .92, None
        height: self.minimum_height
        pos_hint: {"center_x": .5, "center_y": .5}
        padding: dp(24)
        orientation: "vertical"
        canvas.before:
            Color:
                rgba: 1, 1, 1, 0.06
            RoundedRectangle:
                pos: self.pos
                size: self.size
                radius: [18, 18, 18, 18]
            Color:
                rgba: 0, 0, 0, 0.06
            RoundedRectangle:
                pos: (self.x+2, self.y-2)
                size: self.size
                radius: [18, 18, 18, 18]

        # Title label
        Label:
            id: title_label
            text: "Timer foredjfj djd"
            size_hint_y: None
            height: self.texture_size[1] + dp(8)
            halign: "center"
            valign: "middle"
            markup: True
            color: 0.86, 0.78, 0.95, 0.75
            font_size: dp(16)

        # Days label
        Label:
            id: days_label
            text: "0 Days"
            size_hint_y: None
            height: self.texture_size[1] + dp(8)
            halign: "center"
            valign: "middle"
            markup: True
            color: 0.86, 0.78, 0.95, 0.95

        # Time label (HH:MM:SS)
        Label:
            id: time_label
            text: "00:00:00"
            size_hint_y: None
            height: self.texture_size[1] + dp(8)
            halign: "center"
            valign: "middle"
            markup: True
            color: 0.86, 0.78, 0.95, 0.95

    # Bottom copyright
    Label:
        id: copyright_label
        text: "© nimsara rupasingha"
        size_hint: None, None
        size: self.texture_size[0] + dp(20), self.texture_size[1] + dp(10)
        pos_hint: {"center_x": .5, "y": .02}
        halign: "center"
        valign: "middle"
        markup: True
        color: 0.86, 0.78, 0.95, 0.7
        font_size: dp(14)
        canvas.before:
            Color:
                rgba: 1, 1, 1, 0.08
            RoundedRectangle:
                pos: self.pos
                size: self.size
                radius: [12, 12, 12, 12]
"""

class FullscreenCountdownApp(App):
    def build(self):
        self.root_widget = Builder.load_string(KV)
        self.title_label = self.root_widget.ids.title_label
        self.days_label = self.root_widget.ids.days_label
        self.time_label = self.root_widget.ids.time_label
        self.glass = self.root_widget.ids.glass

        # start timer update
        Clock.schedule_interval(self.update_timer, 1)
        # adjust layout when window size changes
        Window.bind(on_resize=self.on_window_resize)
        # initial adjustment
        Clock.schedule_once(lambda dt: self.adjust_layout(), 0.1)
        return self.root_widget

    def on_window_resize(self, window, width, height):
        Clock.schedule_once(lambda dt: self.adjust_layout(), 0.05)

    def update_timer(self, *args):
        now = datetime.now()
        remaining = TARGET_DATE - now

        if remaining.total_seconds() > 0:
            days = remaining.days
            hours = remaining.seconds // 3600
            minutes = (remaining.seconds % 3600) // 60
            seconds = remaining.seconds % 60
            
            self.days_label.text = f"[b]{days} Days[/b]"
            self.time_label.text = f"[b]{hours:02d}:{minutes:02d}:{seconds:02d}[/b]"
        else:
            self.days_label.text = "[b]✔ Time Reached![/b]"
            self.time_label.text = ""

        self.adjust_layout()

    def adjust_layout(self):
        """
        Adjust layout based on orientation:
        - Portrait (width < height): Stack vertically (title + 2 lines)
        - Landscape (width >= height): Show horizontally (title stays separate, timer in 1 line)
        """
        is_landscape = Window.width >= Window.height
        
        if is_landscape:
            # Landscape mode: title stays on top, combine timer into one line
            combined_text = self.days_label.text + "  •  " + self.time_label.text
            self.days_label.text = combined_text
            self.time_label.opacity = 0  # hide second label
            self.time_label.height = 0
            
            # Keep title visible
            self.title_label.opacity = 1
            self.title_label.height = self.title_label.texture_size[1] + dp(8)
            
            # Adjust font size for single line
            self.adjust_font_single_line()
        else:
            # Portrait mode: title + two separate lines
            if self.time_label.opacity == 0:
                # Restore time label if it was hidden
                now = datetime.now()
                remaining = TARGET_DATE - now
                if remaining.total_seconds() > 0:
                    days = remaining.days
                    hours = remaining.seconds // 3600
                    minutes = (remaining.seconds % 3600) // 60
                    seconds = remaining.seconds % 60
                    self.days_label.text = f"[b]{days} Days[/b]"
                    self.time_label.text = f"[b]{hours:02d}:{minutes:02d}:{seconds:02d}[/b]"
                
            self.title_label.opacity = 1
            self.title_label.height = self.title_label.texture_size[1] + dp(8)
            self.time_label.opacity = 1
            self.time_label.height = self.time_label.texture_size[1] + dp(8)
            
            # Adjust font size for each line
            self.adjust_font_two_lines()

    def adjust_font_single_line(self):
        """Adjust font for landscape (single line) mode"""
        available_w = self.glass.width - dp(48)
        if available_w <= 0:
            Clock.schedule_once(lambda dt: self.adjust_layout(), 0.08)
            return

        start_font = max(int(Window.height * 0.12), 18)
        self.days_label.font_size = start_font
        self.days_label.texture_update()
        
        # Shrink if needed
        min_font = 14
        while self.days_label.texture_size[0] > available_w and self.days_label.font_size > min_font:
            self.days_label.font_size -= 1
            self.days_label.texture_update()

    def adjust_font_two_lines(self):
        """Adjust font for portrait (two line) mode"""
        available_w = self.glass.width - dp(48)
        if available_w <= 0:
            Clock.schedule_once(lambda dt: self.adjust_layout(), 0.08)
            return

        # Set font size based on window height
        start_font = max(int(Window.height * 0.08), 16)
        
        # Adjust days label
        self.days_label.font_size = start_font
        self.days_label.texture_update()
        min_font = 12
        while self.days_label.texture_size[0] > available_w and self.days_label.font_size > min_font:
            self.days_label.font_size -= 1
            self.days_label.texture_update()

        # Adjust time label (slightly larger)
        time_font = int(start_font * 1.2)
        self.time_label.font_size = time_font
        self.time_label.texture_update()
        while self.time_label.texture_size[0] > available_w and self.time_label.font_size > min_font:
            self.time_label.font_size -= 1
            self.time_label.texture_update()

if _name_ == "_main_":
    FullscreenCountdownApp().run()
