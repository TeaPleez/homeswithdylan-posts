# Monthly market update kit

Dylan's own branded market update slides (tpl/) plus the script that swaps in each month's VREB figures.
Used by the "Monthly market update" scheduled task. See METHOD.md for where every number comes from.

    python3 mu_render.py data.json outdir     # writes slide-01..05.png + .jpg
