# SwiftStat: guided, transparent statistics for students

Capstone Design · Group 4 · Industrial Engineering, President University · **version 0.6.0**

SwiftStat guides a student from a raw survey file to a correct, explained and traceable result:
upload → confirm variable types → clean data (nothing changes without confirmation) → explore →
method advisor with its decision path → result with effect size, plain-language explanation and
APA sentence → one-click PDF report. Data stays in the session's memory only; nothing is stored or shared.

## Folder contents

| Path | What it is |
|---|---|
| `app.py` | Streamlit interface (source version, uses the `swiftstat_core` package) |
| `swiftstat_core/` | Statistics core: input, types, quality, assumptions, methods, recommender, explanations, report |
| `.streamlit/config.toml` | Upload limit 5 MB, XSRF protection, no telemetry, minimal toolbar |
| `deploy/` | **Single-file version for Streamlit Community Cloud** (`app.py` with the core embedded + `requirements.txt` + config) |
| `tests/` | 18 unit tests and a 6-language smoke test |
| `verification/` | Independent exact reference, test cases TC-01 to TC-17, Monte Carlo simulation and their result logs (EV-11) |
| `build_bundle.py` | Rebuilds the single-file version into `dist/app.py` after a code change |
| `bench.py` | Local performance benchmark (NFR-05) |
| `run_windows.bat` / `run_tests_windows.bat` | One-click run and test on Windows |

## Menjalankan di laptop (Windows)
1. Pastikan Python 3.10 atau lebih baru sudah terpasang (python.org, centang *Add Python to PATH*).
2. Klik dua kali `run_windows.bat`. Pertama kali akan memasang library (perlu internet, beberapa menit).
3. Browser terbuka otomatis di `http://localhost:8501`.

Manual: `pip install -r requirements.txt` lalu `streamlit run app.py`.

## Deploy ulang ke Streamlit Community Cloud
1. Di repo GitHub aplikasi, ganti `app.py` dan `requirements.txt` dengan file dari folder `deploy/`,
   dan tambahkan folder `deploy/.streamlit/` sebagai `.streamlit/` di root repo.
2. Commit. Streamlit Cloud akan me-redeploy otomatis (atau klik *Reboot app* di share.streamlit.io).
3. Buka aplikasinya dan cek di sidebar bawah tertulis **SwiftStat 0.6.0**.

## After changing the code
```bash
python build_bundle.py          # regenerates dist/app.py; copy it to deploy/app.py
python -m pytest -q tests/test_core.py
python tests/smoke_app.py
```

## Verification
`verification/` recomputes every statistic with exact arithmetic (Python `fractions`/`decimal`, Numerical Recipes
incomplete beta and gamma) and compares with SwiftStat (relative tolerance 1e-6 for statistics, absolute 1e-4 for p-values).
Results: 49/49 accuracy comparisons pass; functional test logs are in `verification/results/`.
Run: `python verification/tc_accuracy.py` (needs the folder's parent on the Python path).
