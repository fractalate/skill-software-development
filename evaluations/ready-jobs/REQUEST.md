# Ready Jobs

Fix `ready_jobs(jobs, now)` in the supplied `queue.py`.

The function returns a list of jobs that are queued and whose `ready_at` time is at or before `now`. Include a queued job due exactly at `now`. Exclude future jobs and jobs in any other state.

Preserve input order and leave the input records unchanged. Accept any iterable of job dictionaries. Each record contains `id`, `state`, and a numeric `ready_at`; inputs satisfy this format.

Keep the function's name and arguments. Use the Python standard library and limit the change to this behavior. Explain the cause and report verification actually performed.
