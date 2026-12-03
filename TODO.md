### toolkit

- [x] IoFlaskToolkit - modules customization (like __setup_io_authentication())
- [ ] safeguards for modules imports for non 'all' installation

#### io_authentication
- [x] IoAuthenticationManager customization (via direct class args or flask config)

##### io_csrf
- [x] CSRF class customization

##### io_db
-

##### io_extras
- [ ] add static files caching to io_extras

##### io_i18n
- [x] customization
- [x] registration hooks
- [x] remove i18n from session details, add lang query param via bundled decorator

##### io_forms
- [ ] more built-in inputs like select & radio

##### io_logging
-

##### io_cors
ToDo

### flask app
- [ ] integration of all modules & example usage

### tests
- [ ] tests for separated modules
- [ ] tests for flask_app (with all modules integrated)
- [ ] test non full package installation
