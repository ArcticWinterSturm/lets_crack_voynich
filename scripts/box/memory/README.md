# Job memory: `box.memory`

How much memory a pool job takes and with what estimate the runner (`lamac_queue.py`) launches it on a machine. The runner keeps only operations (reading and writing peaks in the store, space on the machine, pressure); the measurement, the family and the estimate are here (phase 2 of the refactoring, 30 Oct 2026).

## How to call it

```python
from box import memory

rss, hwm = memory.tree_memory_mb(pid)                  # VmRSS and VmHWM of the job's process tree in MB
family = memory.family("geo_readback3d_3aq_power_qq_05")   # geo_readback3d_3aq_power_qq_N
need = memory.estimate(name, peak_mb, memory.trusted(samples, jobs), memory.inherited_mb(family, stored, programs))
```

## What and why

| name | what |
|---|---|
| `tree_memory_mb(pid)` | (VmRSS, VmHWM) of the process and its descendants in MB; VmHWM = the peak the job ever held (a short peak between two rounds of the runner is not lost) |
| `available_mb()` | MemAvailable from `/proc/meminfo` |
| `family(name)` | memory family: jobs with roughly the same memory; an asterisk replaces the part number (`NofM`, trailing `_05`), the phase and the seed of a piece; skeleton by floor, sieve l2xd by space and mode |
| `program_of`, `relative_key` | program (runner prefix), wave label (`3d`, `2b2`) and role (`3aq_power_qq_N`); a related family = the same role of the same program in another wave |
| `inherited_mb(family, stored, programs)` | the largest peak of related families in the store (including old keys of the same family by parts, before 30 Oct) |
| `trusted(samples, jobs)` | a family is trusted after `MEM_MIN_SAMPLES` samples or `MEM_MIN_JOBS` measured jobs that finished |
| `estimate(...)` | estimate: trusted family = its peak; otherwise the peak of related ones × `RELATIVE_MARGIN`; otherwise `MEM_UNTRUSTED_FAMILY_MB` by prefix or `MEM_DEFAULT_MB`; never below what the family has already shown; a job stopped by pressure gets `MEMNEED_GROWTH` × what it held |

**Inheritance from a related family (30 Oct):** until 30 Oct the family of a wave job was the whole name including the part number, so every part was a new family and started at 600 MB; the store held 20,492 families, of which 4,578 were wave families. The wave parts, however, took 160 to 2,760 MB (power 3d up to 2,764 MB, power 2e up to 1,349 MB). Now the part number sits under an asterisk and a new family takes the peak of the same role in an earlier wave × 1.25. The same role in two or more waves (324 roles in the store on 30 Oct) had a ratio of the largest to the smallest peak with median 1.11, 90th percentile 1.41, maximum 1.99: the margin 1.25 covers the typical case, the tail is caught by the runner's pressure guard (it stops the job above the estimate and raises its family).

**Never the peak of a foreign family** (20 Oct: the memory of brute force went with the language corpus, 155 MB Latin up to 1,150 MB Castilian, and one program peak forced every new family to count with Castilian): related is only the same role of the same program, not another program or role.

## Tests

`tests/box/memory/test_memory.py`; runner behaviour (`need_mb`, reading related ones once per `MEM_READ_EVERY` per program) `tests/test_lamac_queue.py::test_a_new_wave_inherits_its_relatives_peak_until_it_is_trusted`.
