# Integration-free Neural Marked Temporal Point Proces (IFNMTPP)

This is the codebase of the NeurIPS 2025 paper "[Addressing Mark Imbalance in Integration-free Neural Marked Temporal Point Processes]()".

The repository provides:

- Real‑world MTPP datasets (Retweet, StackOverflow, Taobao, US‑Earthquake)  
- A generator for synthetic datasets (Hawkes, Poisson, self‑correcting, etc.)  
- A full training pipeline
- Utilities for reproducing results reported in the paper.


## Quick Start

### Install the `uv` environment manager
We use **[uv](https://github.com/astral-sh/uv)** to create a reproducible virtual environment. Follow the [official documentation](https://docs.astral.sh/uv/) for installation:

```bash
# Example (Unix/macOS)
curl -LsSf https://astral.sh/uv/install.sh | sh
```

> **NOTE:** If you prefer `pip` or `conda`, you should install the dependencies manually according to the `pyproject.toml`.

---

### Set up the Python environment

```bash
# Create a new virtual environment and install dependencies
uv sync
```

### Datasets

The real world datasets (Retweet, Stackoverflow, Taobao, USearthquake) can be downloaded [here](https://drive.google.com/file/d/19C7X0n5MT0sl25Y9Wae8JlpSD3f-n4V0/view). Once the file is downloaded, please extract the archive into the repository's `data` folder.

The synthetic datasets (hawkes_1, hawkes_2, poisson, self_correct, stationary renewal) can be generated using `synthetic_data_gen/synthetic_data_generator.py`. Please run `gen.sh` if you want to generate all of them.

```bash
./gen.sh
```

After the data generation finishes, you should move the generated dataset into the `data` folder, then call scripts in `useful_utilities/0.dataset_gen` to compute additional statistics and update `dataset_card.yml`.

### Training & Evaluation

Execute `run_works_in_batch_ifn.sh` in `scripts_tpp` to train the IFNMTPP on all synthetic and real-world datasets. You can check the hyperparameter used to train IFNMTPP in `parameter_set/TPP/ifn_parameter_set.py`.

## Reproducing Paper Results

### Mark Frequency Distribution

Execute the script `useful_utilities/1.dataset_distribution/dataset_distribution.py` to draw the mark frequency distribution of one dataset.

This should reproduce figures presented in Figire 1(a) and Figure 3.

### Conditional Density Function $p^*(m, t)$

**Step 1**: Execute the script `useful_utilities/2.p_mt/evaluate.sh` to get samples from trained IFNMTPP models. Caution: this process can be slow and memory hungry.

**Step 2**: Execute the script `useful_utilities/2.p_mt/draw_pmt.py` to draw $p^*(m, t)$ for each mark $m$ in one dataset.

This should reproduce figures presented in Figire 1(b).

### Thresholding

**Step 1**: After the evaluation has finished, rename the obtained `train_mae_e_data.pkl.bz2` and `test_mae_e_data.pkl.bz2` to `train_mae_e_data_{dataset_name}.pkl.bz2` and `test_mae_e_data_{dataset_name}.pkl.bz2` in `results/TPP/{dataset}/results_...` and place them in `useful_utilities/3.thresholding/rare_mark/<index>/ifn`

**Step 2**: Execute the script `useful_utilities/3.thresholding/thresholding.py`.

This should reproduce the reported results in table 2 5 7. To help users get started quickly, we have included a set of pre‑computed sample result files in `useful_utilities/3.thresholding/rare_mark/1/ifn`.

## Citation

If you find our work useful, please cite our paper in your project.

```bibtex
@article{liu2025ifnmtpp,
  title={Addressing Mark Imbalance in Integration-free Neural Marked Temporal Point Processes},
  author={Liu, Sishun and Deng, Ke and Zhang, Xiuzhen and Ren, Yongli and Wang, Yan},
  booktitle = {NeurIPS},
  year={2025}
}
```

## License

This repository is released under the MIT License.
