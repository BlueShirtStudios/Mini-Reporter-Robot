class InputContainer:
    def __init__(self) -> None:
        self.joy_stick_x = 0
        self.joy_stick_y = 0
        self.joy_stick_btn = 0
        self.onboard_btn1 = 0
        self.onboard_btn2 = 0
        
    def RefreshMap(self) -> None:
        self.joy_stick_x = 0
        self.joy_stick_y = 0
        self.joy_stick_btn = 0
        self.onboard_btn1 = 0
        self.onboard_btn2 = 0