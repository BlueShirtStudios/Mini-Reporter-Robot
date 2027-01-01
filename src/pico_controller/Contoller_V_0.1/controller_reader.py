from machine import ADC, Pin
from input_container import InputContainer

class ControllerReader:
    def __init__(
        self,
        x_adc_pin: int = 1,
        y_adc_pin: int = 0,
        joy_btn_pin: int = 22,
        btn1_pin: int = 6,
        btn2_pin: int = 7,
        red_led_pin: int = 8
    ):
        self.x_axis = ADC(x_adc_pin)
        self.y_axis = ADC(y_adc_pin)
        self.joystick_button = Pin(joy_btn_pin, Pin.IN, Pin.PULL_UP)
        self.onboard_button1 = Pin(btn1_pin, Pin.IN, Pin.PULL_UP)
        self.onboard_button2 = Pin(btn2_pin, Pin.IN, Pin.PULL_UP)
        self.red_led = Pin(red_led_pin, Pin.OUT)

    def poll(self, state: InputContainer) -> InputContainer:
        #Constants for mapping of axis values
        IN_MIN = 0
        IN_MAX = 65535
        OUT_MIN = 10
        OUT_MAX = 170
        
        #Read the button states
        state.onboard_btn1 = self.onboard_button1.value()
        state.onboard_btn2 = self.onboard_button2.value()
        
        #Normalize active-low joystick button to 0 = pressed, 1 = released
        state.joy_stick_btn = 0 if self.joystick_button.value() == 0 else 1
        
        #Read the value of the axis and map to a degree
        x_axis_value = self.x_axis.read_u16()
        y_axis_value = self.y_axis.read_u16()
        state.joy_stick_x = int(self.map_axis_value(x_axis_value, IN_MIN, IN_MAX, OUT_MIN, OUT_MAX))
        state.joy_stick_y = int(self.map_axis_value(y_axis_value, IN_MIN, IN_MAX, OUT_MIN, OUT_MAX))
        
        #Return the updated state of the controller
        print(f"{state.onboard_btn1} | {state.onboard_btn2} | {state.joy_stick_btn} | {state.joy_stick_x}")
        return state
    
    def map_axis_value(self, x: int, in_min: int, in_max: int, out_min: int, out_max) -> float:
        #Map the read values of the joystick to an actual degree value
        return ((x - in_min) * (out_max - out_min) / in_max - in_min) + out_min
    
    def turn_led_on(self):
        self.red_led.on()
        
    def turn_led_off(self):
        self.red_led.off()
        
    def system_shutdown(self):
        #Expected to expand
        self.turn_led_off()