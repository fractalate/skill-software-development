def ready_jobs(jobs, now):
    return [job for job in jobs if job["ready_at"] < now]
