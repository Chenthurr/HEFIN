import pytest
from pydantic import ValidationError

from app.core.config import Settings


def test_development_defaults_remain_usable():
    settings = Settings(_env_file=None)
    assert settings.environment == "development"
    assert settings.debug is True


def test_production_rejects_debug_mode():
    with pytest.raises(ValidationError, match="DEBUG must be false"):
        Settings(
            _env_file=None,
            environment="production",
            debug=True,
            secret_key="a" * 48,
            minio_access_key="production-user",
            minio_secret_key="production-secret",
        )


def test_production_rejects_placeholder_or_short_secret():
    with pytest.raises(ValidationError, match="SECRET_KEY"):
        Settings(
            _env_file=None,
            environment="production",
            debug=False,
            secret_key="change_me",
            minio_access_key="production-user",
            minio_secret_key="production-secret",
        )


def test_production_rejects_default_minio_credentials():
    with pytest.raises(ValidationError, match="MinIO credentials"):
        Settings(
            _env_file=None,
            environment="production",
            debug=False,
            secret_key="s" * 48,
        )


def test_valid_production_configuration_is_accepted():
    settings = Settings(
        _env_file=None,
        environment="production",
        debug=False,
        secret_key="s" * 48,
        minio_access_key="production-user",
        minio_secret_key="production-secret",
    )
    assert settings.environment == "production"
    assert settings.debug is False
