from flask import Flask, current_app, session, request, g
from itsdangerous import URLSafeTimedSerializer
import secrets
from dataclasses import dataclass
from io_flask_toolkit.io_csrf.exceptions import CSRFValidationException

# Different approach, keep this one stateless

DEFAULT_CSRF_TOKEN_TTL = 600  # 10min
DEFAULT_CSRF_TOKEN_SALT = "io_flask_toolkit_salt"
DEFAULT_CSRF_TOKEN_FIELD_NAME = "io_csrf_token"
DEFAULT_CSRF_TOKEN_HTTP_HEADER_NAME = "X-IO-CSRF-TOKEN"
DEFAULT_CSRF_BARE_TOKEN_FIELD_NAME = "io_bare_csrf_token"


@dataclass
class IoCSRFConfig:
    salt_value: str
    token_field_name: str
    bare_token_field_name: str
    token_http_header_name: str
    token_ttl: int


class IoCSRF:
    @staticmethod
    def get_config() -> IoCSRFConfig:
        token_ttl = current_app.config.get(
            "IO_CSRF_TOKEN_TTL", DEFAULT_CSRF_TOKEN_TTL)
        token_field_name = current_app.config.get(
            "IO_CSRF_TOKEN_FIELD_NAME", DEFAULT_CSRF_TOKEN_FIELD_NAME)
        token_http_header_name = current_app.config.get(
            "IO_CSRF_TOKEN_HTTP_HEADER_NAME", DEFAULT_CSRF_TOKEN_HTTP_HEADER_NAME)
        bare_token_field_name = current_app.config.get(
            "IO_CSRF_BARE_TOKEN_FIELD_NAME", DEFAULT_CSRF_BARE_TOKEN_FIELD_NAME)
        salt_value = current_app.config.get(
            "IO_CSRF_TOKEN_SALT", DEFAULT_CSRF_TOKEN_SALT)

        return IoCSRFConfig(token_http_header_name=token_http_header_name,
                            salt_value=salt_value,
                            token_field_name=token_field_name,
                            bare_token_field_name=bare_token_field_name,
                            token_ttl=token_ttl)

    @staticmethod
    def setup(app: Flask):
        app.context_processor(
            lambda: {"io_get_csrf_token": IoCSRF.generate_token})

        app.logger.info("[IoCSRF] initialized")

    @staticmethod
    def generate_token():
        conf = IoCSRF.get_config()
        current_token = g.get(conf.token_field_name)

        if current_token:
            return current_token

        signer = URLSafeTimedSerializer(
            secret_key=str(current_app.secret_key),
            salt=conf.salt_value)

        bare_token = session.get(conf.token_field_name)

        if not bare_token:
            bare_token = secrets.token_hex(nbytes=32)
            session[conf.token_field_name] = bare_token

        signed_token = signer.dumps(bare_token)

        setattr(g, conf.bare_token_field_name, bare_token)
        setattr(g, conf.token_field_name, signed_token)

        return signed_token

    @staticmethod
    def validate_token(signed_token: str | None):
        conf = IoCSRF.get_config()
        session_csrf_token = session.get(conf.token_field_name)

        if not session_csrf_token or not signed_token:
            part = "session" if not session_csrf_token else "request"
            raise CSRFValidationException(f"missing CSRF token in {part}")

        signer = URLSafeTimedSerializer(
            secret_key=str(current_app.secret_key), salt=conf.salt_value)

        try:
            token = signer.loads(s=signed_token, max_age=conf.token_ttl)

        except Exception as e:
            raise CSRFValidationException("CSRF token loading error") from e

        is_match = secrets.compare_digest(token, session_csrf_token)

        if not is_match:
            raise CSRFValidationException("CSRF tokens don't match")

    @staticmethod
    def get_csrf_token_for_current_request():
        conf = IoCSRF.get_config()

        field_name = current_app.config.get(conf.token_field_name)

        if not field_name:
            return None

        form_token = request.form.get(field_name)

        if form_token:
            return form_token

        header_token = request.headers.get(conf.token_http_header_name)

        if header_token:
            return header_token

        return None

    @staticmethod
    def check_csrf_protected_request():
        try:
            current_request_token = IoCSRF.get_csrf_token_for_current_request()
            IoCSRF.validate_token(signed_token=current_request_token)

            return True

        except CSRFValidationException as e:
            current_app.logger.exception(e)

        return False
