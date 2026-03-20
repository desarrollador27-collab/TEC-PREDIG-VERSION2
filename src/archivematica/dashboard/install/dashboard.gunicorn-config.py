# Minimal gunicorn config for dashboard container startup.
import os

user = os.environ.get("AM_GUNICORN_USER", "archivematica")
group = os.environ.get("AM_GUNICORN_GROUP", "archivematica")
bind = os.environ.get("AM_GUNICORN_BIND", "0.0.0.0:8000")
workers = os.environ.get("AM_GUNICORN_WORKERS", "1")
worker_class = os.environ.get("AM_GUNICORN_WORKER_CLASS", "sync")
timeout = os.environ.get("AM_GUNICORN_TIMEOUT", "120")
reload = os.environ.get("AM_GUNICORN_RELOAD", "false")
reload_engine = os.environ.get("AM_GUNICORN_RELOAD_ENGINE", "auto")
accesslog = os.environ.get("AM_GUNICORN_ACCESSLOG", None)
errorlog = os.environ.get("AM_GUNICORN_ERRORLOG", "-")
loglevel = os.environ.get("AM_GUNICORN_LOGLEVEL", "info")
proc_name = os.environ.get("AM_GUNICORN_PROC_NAME", "archivematica-dashboard")
