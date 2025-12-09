from apscheduler.schedulers.background import BackgroundScheduler


_scheduler: BackgroundScheduler | None = None


def start_jobs() -> None:
	"""Inicializa el scheduler y registra los jobs periódicos.

	Por ahora no registra ningún job concreto; sirve solo para que
	la aplicación arranque sin errores. Cuando tengas tareas ETL,
	añádelas aquí usando `_scheduler.add_job(...)`.
	"""

	global _scheduler

	if _scheduler is not None and _scheduler.running:
		return

	_scheduler = BackgroundScheduler()

	# Aquí podrás registrar tus futuros jobs, por ejemplo:
	# _scheduler.add_job(sync_markets, "interval", minutes=5)

	_scheduler.start()


def shutdown_jobs() -> None:
	"""Detiene el scheduler si está en ejecución."""

	global _scheduler

	if _scheduler is not None:
		_scheduler.shutdown(wait=False)
		_scheduler = None

