import logging
import logging.handlers
import os
import sys

sys.path.append("../..")
sys.path.append("..")


def init_logging(path: str, filename: str) -> None:
    logger = logging.getLogger(__package__)

    # Set up the logger to log all levels to both console and file.
    logger.setLevel(logging.DEBUG)
    logFormatter = logging.Formatter(
        "%(asctime)s.%(msecs)03d  %(levelname)-8s [%(filename)s:%(lineno)d] %(message)s"
    )

    log_file_name = f"{path}/{filename}.log"
    should_roll_over = os.path.isfile(log_file_name)

    fileHandler = logging.handlers.RotatingFileHandler(
        log_file_name, mode="w", backupCount=5, encoding="utf-8", maxBytes=1024 * 1024 * 5
    )
    if should_roll_over:  # log already exists, roll over!
        fileHandler.doRollover()
    fileHandler.setFormatter(logFormatter)
    logger.addHandler(fileHandler)

    consoleHandler = logging.StreamHandler(sys.stdout)
    consoleHandler.setFormatter(logFormatter)
    logger.addHandler(consoleHandler)

    # Disabling detailed logging from 3rd party libraries that most likely are no help to us.
    logging.getLogger("boto3").setLevel(logging.ERROR)
    logging.getLogger("botocore").setLevel(logging.ERROR)
    logging.getLogger("nose").setLevel(logging.ERROR)
    logging.getLogger("s3transfer").setLevel(logging.ERROR)
    logging.getLogger("chardet").setLevel(logging.ERROR)
    logging.getLogger("urllib3").setLevel(logging.ERROR)
    logging.getLogger("smart_open").setLevel(logging.ERROR)
    logging.getLogger("pyppeteer").setLevel(logging.ERROR)
    logging.getLogger("asyncio").setLevel(logging.ERROR)
    logging.getLogger("websockets").setLevel(logging.ERROR)

    # disable uvicorn logs
    logging.getLogger("uvicorn.error").handlers = []
    logging.getLogger("uvicorn.error").propagate = False
    logging.getLogger("uvicorn.error").setLevel(logging.DEBUG)

    logging.getLogger("uvicorn.access").handlers = []
    logging.getLogger("uvicorn.access").propagate = False
    logging.getLogger("uvicorn.access").setLevel(logging.DEBUG)

    logging.getLogger("uvicorn.asgi").handlers = []
    logging.getLogger("uvicorn.asgi").propagate = True
    logging.getLogger("uvicorn.asgi").setLevel(logging.DEBUG)


def handle_exception(exc_type, exc_value, exc_traceback):
    logger = logging.getLogger(__package__)
    if issubclass(exc_type, KeyboardInterrupt):
        sys.__excepthook__(exc_type, exc_value, exc_traceback)
        return

    logger.error("Uncaught exception", exc_info=(exc_type, exc_value, exc_traceback))


sys.excepthook = handle_exception
