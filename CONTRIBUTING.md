# Contributing to NEXA / Cómo contribuir

Thank you for your interest in NEXA. Contributions are welcome, especially documentation improvements, reproducible bug reports, tests, and focused code changes.

Gracias por tu interés en NEXA. Agradecemos mejoras de documentación, reportes reproducibles de errores, pruebas y cambios de código bien delimitados.

## Before opening a pull request / Antes de abrir un Pull Request
- Search existing issues to avoid duplicate work. / Revisa los issues existentes para evitar duplicados.
- Explain the problem and expected behavior. / Explica el problema y el comportamiento esperado.
- Add or update tests for code changes. / Añade o actualiza pruebas.
- Keep each pull request focused. / Mantén cada PR enfocado.
- Never commit API keys, broker credentials, personal data, or private trading records. / Nunca publiques claves, credenciales, datos personales ni registros privados.
- Do not describe experimental output as a guaranteed market prediction. / No presentes resultados experimentales como predicciones garantizadas.

## Development setup / Preparación
~~~bash
python -m venv .venv
python -m pip install -e ".[dev]"
pytest
~~~

## Pull request checklist / Lista de verificación
- [ ] The change has a clear purpose. / El cambio tiene un propósito claro.
- [ ] Tests pass locally. / Las pruebas pasan localmente.
- [ ] Documentation is updated where needed. / La documentación está actualizada.
- [ ] No secrets or sensitive information are included. / No se incluyen secretos ni información sensible.
