from asyncio import sleep
from faststream import FastStream, Logger
from faststream.redis import RedisBroker


broker = RedisBroker()
app = FastStream(broker)

@broker.subscriber('topico_a')
@broker.publisher('topico_b')
@broker.publisher('topico_c')
async def handler_a(message, logger: Logger):
    logger.warning('topico_a')
    await sleep(3)
    return message

@broker.subscriber('topico_b')
async def handler_b(message, logger: Logger):
    logger.warning('topico_b')
    await sleep(3)
    return message


@broker.subscriber('topico_c')
@broker.publisher('topico_a')
async def handler_c(message, logger: Logger):
    logger.warning('topico_c')
    await sleep(3)
    return message