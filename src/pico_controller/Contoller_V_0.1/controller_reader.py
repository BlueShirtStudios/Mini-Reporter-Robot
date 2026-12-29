from machine import ADC, Pin
from input_container import InputContainer

class ControllerReader:
    def __init__(
        self,
        x_adc_pin: int = 1,
        y_adc_pin: int = 0,
        joy_btn_pin: int = 22,
        btn1_pin: int = 9,
        btn2_pin: int = 10,
    ):
        self.x_axis = ADC(x_adc_pin)
        self.y_axis = ADC(y_adc_pin)
        self.joystick_button = Pin(joy_btn_pin, Pin.IN, Pin.PULL_UP)
        self.onboard_button1 = Pin(btn1_pin, Pin.IN, Pin.PULL_DOWN)
        self.onboard_button2 = Pin(btn2_pin, Pin.IN, Pin.PULL_DOWN)

    def poll(self, state: InputContainer) -> InputContainer:
        state.onboard_btn1 = self.onboard_button1.value()
        state.onboard_btn2 = self.onboard_button2.value()
        
        #Normalize active-low joystick button to 0 = pressed, 1 = released
        state.joy_stick_btn = 0 if self.joystick_button.value() == 0 else 1
        state.joy_stick_x = self.x_axis.read_u16()
        state.joy_stick_y = self.y_axis.read_u16()
        
        return state