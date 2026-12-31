# tb_progression

Progression from *Mtb* infection to active TB, by age, estimated from modern contact cohorts (Trauer et al. 2016, Sloot
et al. 2014; Reichler et al. 2018 to be added), and natural history from infection to outcome. Built on
[summer4](https://github.com/monash-emu/summer4).

It is the second of two analyses. The first, [tb_acf](https://github.com/monash-emu/tb_acf), estimates the natural history
of untreated active TB from historical cohorts of (essentially) adults: a landscape of disease by extent and by focus.
This project takes that model and its fit as given, by installing `tb_acf` at a tag (`pixi.toml`), and overlays progression
from infection on it.

| Step | What it does | Code | Notebook |
|---|---|---|---|
| Contact cohorts | Progression after infection in contacts | `tb_progression.latency_data` | [`01-LatencyCohorts`](notebooks/01-LatencyCohorts.ipynb) |
| Progression stage | Fits progression from infection to the contacts' diagnoses, through the landscape and detection in contacts | `tb_progression.model`, `.likelihood`, `.fit` | [`02-ProgressionStage`](notebooks/02-ProgressionStage.ipynb) |
| Natural history | The untreated course of a newly infected person, from infection to outcome | `tb_progression.natural_history` | [`02-ProgressionStage`](notebooks/02-ProgressionStage.ipynb) |

Method: [`docs/progression-stage.md`](docs/progression-stage.md) (draft). What to do next: [`TASKS.md`](TASKS.md).

```bash
pixi install      # the environment, including tb_acf and summer4
pixi run check    # the tests, then every notebook
```

The code and its history up to January 2027 come from `tb_acf`.
