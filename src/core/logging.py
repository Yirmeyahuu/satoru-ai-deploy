from logging import getLogger, StreamHandler, Formatter, INFO

logger = getLogger("satoru-ai-service")
logger.setLevel(INFO)

handler = StreamHandler()
handler.setLevel(INFO)

formatter = Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)

logger.addHandler(handler)