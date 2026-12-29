import asyncio
from ble_peripheral import BleControllerServer
from controller_reader import ControllerReader
from input_container import InputContainer


async def input_loop(
    reader: ControllerReader, state: InputContainer, period_ms: int = 20
) -> None:
    while True:
        reader.poll(state)
        await asyncio.sleep_ms(period_ms)


async def main() -> None:
    state = InputContainer()
    reader = ControllerReader()
    ble = BleControllerServer()

    await asyncio.gather(
        input_loop(reader, state, period_ms=20),
        ble.serve(state, period_ms=100),
    )


asyncio.run(main())