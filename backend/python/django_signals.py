"""
Audit logging for Django models via post_save/post_delete signals.

Provides an AuditLog model and a `register` helper that any model can use
to opt into automatic audit trail creation on create/update/delete.

Usage:
    from .audit import
