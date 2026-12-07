from typing import Any
import os
import json
from flask import Flask, has_app_context, request, redirect
from io_flask_toolkit.core import ExtensionDepModule
from urllib.parse import urlencode


class IoI18n(ExtensionDepModule):
    def __init__(self, translations_path: str,
                 lang_query_key: str = "lang", default_lang: str = "en"):

        self.__lang_query_key = lang_query_key
        self.__default_lang = default_lang
        self.__translations_path = translations_path

        self.__translations: dict[str, dict[str, Any]] = {}
        self.__localizable_endpoints: set[str] = set()

    @property
    def lang_query_key(self):
        return self.__lang_query_key

    @property
    def localizable_endpoints(self):
        return self.__localizable_endpoints
    
    def add_endpoint_to_localizables(self, endpoint: str):
        if endpoint not in self.__localizable_endpoints:
            self.__localizable_endpoints.add(endpoint)

    def current_language(self):
        return request.args.get(self.lang_query_key)

    def __load_translations(self):
        if not os.path.exists(self.__translations_path):
            raise Exception(
                f"[IoI18n] translations directory {self.__translations_path} doesn't exist")

        for file in os.listdir(self.__translations_path):
            if file.endswith(".json"):
                translation_label = file.replace(".json", "")
                file_path = os.path.join(self.__translations_path, file)

                with open(file_path, "r") as i18n_file:
                    json_content = json.loads(i18n_file.read())

                self.__translations[translation_label] = json_content

    def t(self, i18n_key: str, format: dict[str, str | int] | None = None) -> str:
        if not has_app_context():
            raise Exception(
                "[IoI18n] i18n context processor called outside app context")

        language_key = request.args.get(self.__lang_query_key)

        if not language_key:
            return i18n_key

        language_data = self.__translations.get(language_key)

        if not language_data:
            return i18n_key

        split_i18n_key = i18n_key.split(".")

        current_i18n_item = language_data.get(split_i18n_key[0])
        split_i18n_key.pop(0)

        if not current_i18n_item:
            return i18n_key

        for key in split_i18n_key:
            current_i18n_item = current_i18n_item.get(key)

            if current_i18n_item is None:
                break

        if current_i18n_item is None:
            return i18n_key

        if format is not None and isinstance(current_i18n_item, str):
            return current_i18n_item.format(**format)

        return current_i18n_item

    def setup(self, app: Flask):
        self.__load_translations()
        app.logger.info(
            f"[I18n] {len(self.__translations.keys())} translation files has been loaded")

        app.context_processor(lambda: {
                              "io_i18n_current_lang": self.current_language()})
        app.context_processor(lambda: {"io_i18n": self.t})

        app.logger.info("[I18n] has been initialized")

    def redirect_to_localized_route(self):
        query_params = request.args.to_dict()
        query_params[self.__lang_query_key] = self.__default_lang

        target_url = f"{request.path}?{urlencode(query_params)}"

        return redirect(target_url, code=302)
    
    def should_add_localization_query_param(self) -> bool:
        if request.endpoint not in self.__localizable_endpoints:
            return False

        current_req_lang_key = request.args.get(self.__lang_query_key)
        if (current_req_lang_key is not None) and (current_req_lang_key in self.__translations.keys()):
            return False
        
        return True

    def before_request(self):
        if not has_app_context():
            raise Exception(
                "[IoI18n] i18n before request handler called outside app context")

        if not self.should_add_localization_query_param():
            return

        return self.redirect_to_localized_route()
