"""Run the Kaggle CLI with a proxy-injected token (skips local token introspection)."""
import os, sys
os.environ.setdefault("KAGGLE_API_TOKEN", "proxy-injected")
os.environ.setdefault("REQUESTS_CA_BUNDLE", "/root/.ccr/ca-bundle.crt")
from kaggle.api.kaggle_api_extended import KaggleApi
import inspect
_USER = os.environ.get("KAGGLE_USERNAME", "tarunyasagar")
try:   # kaggle >= 2.2 unpacks (username, expires_at) from _introspect_token; older versions take the username alone
    _pair = "username, expires_at" in inspect.getsource(KaggleApi._authenticate_with_access_token)
except (AttributeError, OSError, TypeError):
    _pair = False
KaggleApi._introspect_token = (lambda self, tok: (_USER, None)) if _pair else (lambda self, tok: _USER)
from kaggle.cli import main
sys.exit(main())
