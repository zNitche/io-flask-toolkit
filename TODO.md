### toolkit

- [x] IoFlaskToolkit - modules customization (like __setup_io_authentication())
- [x] modules refactoring so `from io_flask_toolkit.io_i18n.i18n import IoI18n` becomes `from io_flask_toolkit.io_i18n.module import IoI18n`
- [x] safeguards for modules imports for non 'all' installation

#### io_authentication
- [x] IoAuthenticationManager customization (via direct class args or flask config)

##### io_csrf
- [x] CSRF class customization

##### io_db
-

##### io_static
- [x] extract static files caching from io_extras

##### io_extras
- [x] add static files caching to io_extras

##### io_i18n
- [x] customization
- [x] registration hooks
- [x] remove i18n from session details, add lang query param via bundled decorator
- [x] selectable localizable routes

##### io_forms
- [ ] more built-in inputs like select & radio
- [ ] customizable validators and inputs (external) 

##### io_logging
-

##### io_cors
- [x] IoCORS configurable class
- [x] modifying response via flask's after_request
- [ ] decorator for per route cors override
- [x] tweak IoCORS to support per url (e.g. /api/*) cors rules

### flask app
- [ ] integration of all modules & example usage

### tests
- [ ] tests for separated modules
- [ ] tests for flask_app (with all modules integrated)
- [ ] test non full package installation
