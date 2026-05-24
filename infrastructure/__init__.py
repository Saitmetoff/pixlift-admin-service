"""External system clients for Admin_Service.

Anything that talks to a third party (Production_DB, audit log
object store, admin IdP) lives here, not in ``domain``. Concrete
modules (``db/session.py``, ``auditlog/client.py``, etc.) are added
by their respective spec tasks.
"""
