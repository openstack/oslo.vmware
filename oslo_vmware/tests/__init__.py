from oslo_service import backend

# Test discovery imports modules that resolve looping calls at import time.
backend.register_backend_default_hook(lambda: backend.BackendType.THREADING)
