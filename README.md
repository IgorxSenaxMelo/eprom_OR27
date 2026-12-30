# Supplementary material: E-PROM: Which Uncertainty Matters in Group Decisions with Few Comparisons?

Igor Sena Melo, Orivalde Soares da Silva Júnior and Antonio Eduardo Carrilho da Cunha
Military Institute of Engineering (IME), Rio de Janeiro, Brazil

This package contains the input data of the honeymoon case and the code that produces the results of the paper. E-PROM itself is available at https://e-prom-mb726bdretiwfxcox2hz6n.streamlit.app/

## Data (`data/`)

| File | Content |
| --- | --- |
| `decision_matrix.csv` | Ratings (1-9) and costs (R$) of the ten destinations, for each decision maker |
| `judgments.csv` | Comparisons with the reference criterion, precision of the ratings, confidence in the weights and resulting crisp weights |
| `evaluations.xlsx`, `fahp_express.xlsx`, `configuration.json` | The same inputs in the format read by E-PROM, with preference functions, q and p |

DM1 is the first author and DM2 is his fiancée. For six destinations (Chile, Northeast Brazil, Germany, Dolomites, Turkey, Croatia), an AI assistant proposed starting ratings and costs. The decision makers changed 62 of these 96 values.

In all files, A1 = Switzerland, A2 = Vienna/Budapest, A3 = Caribbean cruise, A4 = Rome, A5 = Chile, A6 = Northeast Brazil, A7 = Germany, A8 = Dolomites, A9 = Turkey, A10 = Croatia.

## Code (`code/`)

`core/` holds the calculation modules of E-PROM (version 9.0.1). `unc.py` varies the uncertainty of weights and ratings separately, `sim.py` generates the random problems and `case_data.py` loads the case.

| Script | Result in the paper | Time |
| --- | --- | --- |
| `01_table2_ranking.py` | Table 2 | seconds |
| `02_case_same_levels.py` | Fig. 2a, 16 combinations, results for each person | seconds |
| `03_case_one_criterion.py` | Low precision in one criterion only | seconds |
| `04_case_stated_levels.py` | Fig. 2a, levels stated by the couple | 10 s |
| `05_simulated_problems.py` | Raw results: 3,600 problems with six criteria, 900 with four or ten | 4 min |
| `06_simulated_summary.py` | Fig. 2b and summary of the simulated problems (needs 05) | seconds |
| `07_simulated_mixed_levels.py` | Random level for each person and criterion (needs 05) | 1 min |
| `08_other_parameters.py` | Other preference functions, q and p; three times wider weights | 1 min |
| `09_figure2.py` | Draws Fig. 2 from the values reported by the scripts above | seconds |

Times measured with two processor cores.

    pip install -r requirements.txt
    cd code
    python 01_table2_ranking.py

Tested with Python 3.13. All random seeds are fixed.

## Results (`results/`)

Output of each script. In `simulated_problems.csv`, the column names join three parts:

- `s_` share of runs in which the crisp winner stays first; `d_` 1 if the winner of the E-PROM model differs from the crisp one; `c_` 1 if the most frequent winner of the runs differs from the crisp one;
- `w` only weights uncertain; `r` only ratings; `b` both;
- `H`, `M`, `L` high, medium and low certainty.

`E`, `n` and `K` are the numbers of decision makers, alternatives and criteria, `dis` is the level of disagreement and `gap` is the lead of the crisp winner. In `simulated_mixed_levels.csv`, `w`, `r` and `b` are shares with random levels; `chk_w` and `chk_r` repeat the medium level as a check.
