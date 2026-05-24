"""Admin_Service business domains.

Each subpackage owns its own router, services, and models for one
admin business area (auth/identities, moderation, etc.). Routers are
wired into ``main.py`` via ``app.include_router(...)`` in later tasks.
"""
