"""Pytest configuration and fixtures."""

from __future__ import annotations

import pytest


@pytest.fixture
def python_project_files() -> list[str]:
    """Realistic Python project with package structure."""
    return [
        "src/myapp/__init__.py",
        "src/myapp/core/__init__.py",
        "src/myapp/core/utils.py",
        "src/myapp/core/models.py",
        "src/myapp/services/__init__.py",
        "src/myapp/services/auth.py",
        "src/myapp/services/payment.py",
        "src/myapp/api/__init__.py",
        "src/myapp/api/handlers.py",
        "src/myapp/api/middleware.py",
        "src/myapp/db/__init__.py",
        "src/myapp/db/connection.py",
        "src/myapp/db/query_builder.py",
        "tests/__init__.py",
        "tests/unit/__init__.py",
        "tests/unit/test_models.py",
        "tests/unit/test_auth.py",
        "tests/integration/__init__.py",
        "tests/integration/test_api.py",
        "pyproject.toml",
        "setup.py",
    ]


@pytest.fixture
def multi_language_project_files() -> list[str]:
    """Realistic monorepo with Python, TypeScript, and JavaScript."""
    return [
        "backend/src/api/__init__.py",
        "backend/src/api/utils.py",
        "backend/src/api/handlers.py",
        "backend/src/models/__init__.py",
        "backend/src/models/user.py",
        "backend/src/services/__init__.py",
        "backend/src/services/auth.py",
        "backend/tests/test_models.py",
        "backend/tests/test_auth.py",
        "frontend/src/utils.ts",
        "frontend/src/api.ts",
        "frontend/src/types.ts",
        "frontend/src/components/Button.tsx",
        "frontend/src/hooks/useAuth.ts",
        "frontend/src/stores/userStore.ts",
        "frontend/tests/Button.test.tsx",
        "libs/utils/src/utils.js",
        "libs/utils/src/helpers.js",
        "libs/utils/src/math.js",
        "libs/config/src/config.js",
    ]


@pytest.fixture
def django_project_files() -> list[str]:
    """Realistic Django project structure."""
    return [
        "manage.py",
        "config/__init__.py",
        "config/settings.py",
        "config/urls.py",
        "config/wsgi.py",
        "apps/__init__.py",
        "apps/accounts/__init__.py",
        "apps/accounts/models.py",
        "apps/accounts/views.py",
        "apps/accounts/serializers.py",
        "apps/accounts/urls.py",
        "apps/accounts/migrations/__init__.py",
        "apps/posts/__init__.py",
        "apps/posts/models.py",
        "apps/posts/views.py",
        "apps/posts/serializers.py",
        "apps/posts/utils.py",
        "apps/posts/helpers.py",
        "apps/posts/migrations/__init__.py",
        "apps/common/__init__.py",
        "apps/common/models.py",
        "apps/common/utils.py",
        "tests/__init__.py",
        "tests/test_accounts.py",
        "tests/test_posts.py",
        "pytest.ini",
    ]


@pytest.fixture
def monorepo_files() -> list[str]:
    """Realistic monorepo with multiple services."""
    return [
        "services/api/src/main.py",
        "services/api/src/core/__init__.py",
        "services/api/src/core/config.py",
        "services/api/src/handlers/__init__.py",
        "services/api/src/handlers/auth.py",
        "services/api/src/handlers/users.py",
        "services/api/src/utils.py",
        "services/api/tests/test_handlers.py",
        "services/worker/src/main.py",
        "services/worker/src/tasks/__init__.py",
        "services/worker/src/tasks/email.py",
        "services/worker/src/tasks/notifications.py",
        "services/worker/src/utils.py",
        "services/worker/tests/test_tasks.py",
        "apps/web/src/pages/index.tsx",
        "apps/web/src/utils.ts",
        "apps/web/src/api/client.ts",
        "apps/web/src/components/Header.tsx",
        "apps/web/tests/Header.test.tsx",
        "libs/shared/src/types.ts",
        "libs/shared/src/utils.ts",
        "libs/sdk/src/index.py",
        "libs/sdk/src/client.py",
    ]


@pytest.fixture
def typescript_project_files() -> list[str]:
    """Realistic TypeScript/React project structure."""
    return [
        "src/index.tsx",
        "src/App.tsx",
        "src/utils.ts",
        "src/hooks/useAuth.ts",
        "src/hooks/useFetch.ts",
        "src/components/Button.tsx",
        "src/components/Form.tsx",
        "src/pages/Home.tsx",
        "src/pages/Dashboard.tsx",
        "src/services/api.ts",
        "src/services/auth.ts",
        "src/store/index.ts",
        "src/store/auth.ts",
        "src/types/index.ts",
        "src/types/models.ts",
        "tests/unit/utils.test.ts",
        "tests/unit/hooks/useAuth.test.ts",
        "tests/e2e/login.test.ts",
        "package.json",
        "tsconfig.json",
    ]


@pytest.fixture
def go_project_files() -> list[str]:
    """Realistic Go project structure."""
    return [
        "cmd/server/main.go",
        "cmd/migration/main.go",
        "cmd/worker/main.go",
        "internal/api/handlers.go",
        "internal/api/middleware.go",
        "internal/api/utils.go",
        "internal/db/connection.go",
        "internal/db/migrations.go",
        "internal/models/user.go",
        "internal/models/post.go",
        "internal/services/auth.go",
        "internal/services/email.go",
        "pkg/config/config.go",
        "pkg/config/utils.go",
        "pkg/logger/logger.go",
        "pkg/cache/redis.go",
        "test/unit/api_test.go",
        "test/integration/db_test.go",
        "go.mod",
        "go.sum",
        "Makefile",
    ]
