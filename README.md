# PythonAPI

Python version of MyLightERP API following Domain-Driven Design (DDD) and Clean Architecture principles.

## Project Structure

```
my-python-api/
├── src/
│   ├── Core/
│   │   ├── Domain/           # Domain entities, value objects, repositories interfaces
│   │   ├── Application/      # Use cases, application services
│   │   └── Infrastructure/   # Database, external services, repository implementations
│   └── services/
│       ├── Pythonapi.Domain/      # Domain-specific repository interfaces
│       ├── Pythonapi.Infrastructure/ # Repository implementations, persistence
│       ├── Pythonapi.Application/  # Application services, mapping
│       └── Pythonapi.Api/          # FastAPI controllers and web configuration
├── tests/                    # Integration and unit tests
├── requirements.txt          # Project dependencies
├── pyproject.toml           # Project configuration
└── README.md                # This file
```

## Setup

1. Create and activate virtual environment:
```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
uvicorn src.presentation.main:app --reload
```

## Architecture

This project follows Clean Architecture principles:

- **Domain Layer**: Contains business logic and domain models
- **Application Layer**: Contains use cases and application services
- **Infrastructure Layer**: Contains technical implementations
- **Presentation Layer**: Contains API endpoints and controllers

## Development

- Use `black` for code formatting
- Use `isort` for import sorting
- Use `flake8` for linting
- Use `mypy` for type checking
- Use `pytest` for testing

## License

MIT License
