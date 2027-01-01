import asyncio
from ble_peripheral import BleControllerServer
from controller_reader import ControllerReader
from input_container import InputContainer


async def input_loop(reader: ControllerReader, state: InputContainer, period_ms: int = 20) -> None:
    while True:
        #Read the state from the controller
        reader.poll(state)
        await asyncio.sleep_ms(period_ms)
        
async def run_app(reader: ControllerReader, ble: BleControllerServer, state: InputContainer) -> None:
    tasks = [
        asyncio.create_task(input_loop(reader, state, period_ms=20)),
        asyncio.create_task(ble.serve(state, period_ms=100)),
    ]
    try:
        await asyncio.gather(*tasks)
    finally:
        for t in tasks:
            t.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)

def main() -> None:
    try:
        #Define all our objects
        state = InputContainer()
        reader = ControllerReader()
        ble = BleControllerServer()
        
        #Turn on the LED on the controller
        reader.turn_led_on()

        #Run our the functions
        asyncio.run(run_app(reader, ble, state))
           
    except KeyboardInterrupt:
        print("Keyboard Interrupt Trigger.")
        
    finally:
        try:
            reader.turn_led_off()
        finally:
            reader.system_shutdown()

#Entry point for the application
main()