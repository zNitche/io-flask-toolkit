import os
import logging
from logging.handlers import TimedRotatingFileHandler


def setup(logger: logging.Logger, logs_path: str | None, is_debug: bool, backup_log_files_count: int | None):
    if is_debug:
        logger.setLevel(logging.DEBUG)
    else:
        logger.setLevel(logging.INFO)

    setup_serial(logger=logger)

    if logs_path is not None and backup_log_files_count is not None:
        setup_logs_file(path=logs_path, logger=logger,
                        backup_log_files_count=backup_log_files_count)


def set_logs_path(filename: str | None, path: str | None) -> str | None:
    if filename is None or path is None:
        return None

    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)

    return os.path.join(path, filename)


def setup_serial(logger: logging.Logger):
    formatter = get_formatter(with_day=False)

    console_logger = logging.StreamHandler()
    console_logger.setFormatter(formatter)

    logger.addHandler(console_logger)  # type: ignore


def setup_logs_file(logger: logging.Logger, path: str, backup_log_files_count: int):
    formatter = get_formatter()

    file_handler = TimedRotatingFileHandler(filename=path,
                                            when="midnight",
                                            encoding="utf-8",
                                            backupCount=backup_log_files_count)
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)  # type: ignore


def get_formatter(with_day: bool = True) -> logging.Formatter:
    format = "%Y-%m-%d %H:%M:%S" if with_day else "%H:%M:%S"

    formatter = logging.Formatter(
        "{asctime} - {name} - {levelname} - {message}",
        style="{",
        datefmt=format,
    )

    return formatter
