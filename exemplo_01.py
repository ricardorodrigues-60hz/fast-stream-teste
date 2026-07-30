from faststream import FastStream
from faststream.redis import RedisBroker
from pydantic import BaseModel
from fast_depends import Depends

broker = RedisBroker()
app = FastStream(broker)

class Event(BaseModel):
    id: int | None = None
    message: str

async def get_session():
    yield ...

@broker.subscriber('test')
async def handler(
    trace_id: int,
    message: Event,
    session = Depends(get_session),
    ):
    print(message)
    return message



@broker.subscriber('topico_a')
async def handler_a(modelo_do_evento: Event):
    # Chamada
    await broker.publish(
        modelo_do_evento,
        'topico_b',
        )

@broker.subscriber('topico_b')
async def handler_b(modelo_do_evento: Event):
    return modelo_do_evento
