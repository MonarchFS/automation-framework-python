# """
# Centralized logging utility.
#
# Design decisions:
# - Use a RotatingFileHandler to keep log files bounded in size.
# - Add a console handler for local runs.
# - Expose configure_logging() to initialize handlers (called once per test session).
# - Expose get_logger(name) so modules can easily get a configured logger.
# - Keep formatting simple and readable for interview clarity.
#
# This file does two things:
#
# Sets up logging configuration once
#
# Gives us a logger object to use anywhere
#
# Think of it like a central log manager.
# """
#
# # utils/logger.py
#
# import logging
# import os
# from logging.handlers import RotatingFileHandler
#
#
# def configure_logging(log_file="logs/test_run.log", level="INFO"):
#     """
#     Configure logging once per test session.
#     """
#
#     os.makedirs("logs", exist_ok=True)
#
#     log_level = getattr(logging, level.upper(), logging.INFO)
#
#     root_logger = logging.getLogger()
#     root_logger.setLevel(log_level)
#
#     # Remove existing handlers (important fix)
#     root_logger.handlers.clear()
#
#     # Console handler
#     console_handler = logging.StreamHandler()
#     console_format = logging.Formatter(
#         "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
#     )
#     console_handler.setFormatter(console_format)
#     root_logger.addHandler(console_handler)
#
#     # File handler
#     file_handler = RotatingFileHandler(
#         log_file,
#         maxBytes=5 * 1024 * 1024,
#         backupCount=3
#     )
#     file_format = logging.Formatter(
#         "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
#     )
#     file_handler.setFormatter(file_format)
#     root_logger.addHandler(file_handler)