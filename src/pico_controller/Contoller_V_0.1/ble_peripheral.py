import aioble
import asyncio
import bluetooth
from input_container import InputContainer


class BleControllerServer:
    #Defined constants for BLE client and "server"
    SERVICE_UUID = bluetooth.UUID("19b10000-e8f2-537e-4f6c-d104768a1214")
    CHAR_UUID = bluetooth.UUID("19b10001-e8f2-537e-4f6c-d104768a1214")

    def __init__(self, device_name: str = "PicoW_Controller", adv_interval_us: int = 250_000):
        self.device_name = device_name
        self.adv_interval_us = adv_interval_us

        #Create the service
        service = aioble.Service(self.SERVICE_UUID)
        
        #Set service characteristics
        self.characteristic = aioble.Characteristic(
            service, self.CHAR_UUID, read=True, notify=True
        )
        
        #Register the service to the asyncio register
        aioble.register_services(service)

    @staticmethod
    def encode_state(state: InputContainer) -> bytes:
        #Encode the input from the controller by turning them into ray bytes
        return (
            f"{state.joy_stick_x},{state.joy_stick_y},"
            f"{state.joy_stick_btn},{state.onboard_btn1},{state.onboard_btn2}"
        ).encode()

    async def serve(self, state: InputContainer, period_ms: int = 100) -> None:
        #Serve the content to the connected client
        while True:
            
            #Attempt to establish the connection
            print("Waiting for connection...")
            async with await aioble.advertise(
                self.adv_interval_us,
                name=self.device_name,
                services=[self.SERVICE_UUID],
            ) as connection:
                
                #If the connection has been established, we reach this point. Else an error would be triggered
                print("Connected to:", connection.device)
                try:
                    #Send the input to the client device
                    while connection.is_connected():
                        payload = self.encode_state(state)
                        self.characteristic.write(payload)
                        self.characteristic.notify(connection, payload)
                        print("Sent:", payload)
                        await asyncio.sleep_ms(period_ms)
                        
                except aioble.DeviceDisconnectedError:
                    pass
                
            print("Disconnected. Restarting advertising...")