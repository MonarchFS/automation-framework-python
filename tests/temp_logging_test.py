import logging

logging.basicConfig(level=logging.INFO,
        format = "%(asctime)s | %(levelname)s | %(message)s",
        filename = "./logs/test.log",
                    )

logging.info("saving to file")