# parameter sets of model ahp

realworld_training_hyperparameter_list = {
    "file_name": "start.py",
    "single": [
        "--no_seed",
        "--dataloader_name", "generic",
        "--model_name", "ahp",
        "--lr", "0.002",
        "--save_mode", "best",
        "--lr_sched",
        "--op_name", "AdamW",
        "--optim_config", "optimizer.yml",
        "--n_cycles", "0.5",
        # "--wandb"
    ],
    'index':
    {
        'multiple':[
            "--dataset_name", ["stackoverflow", "retweet", "bookorder", "taxi", "taobao", "usearthquake", "volcano", "amazon"],
            "--dataloader_config", ["stackoverflow/ahp_dl.yml", "retweet/ahp_dl.yml", \
                                    "bookorder/ahp_dl.yml", \
                                    "taxi/ahp_dl.yml", "taobao/ahp_dl.yml", \
                                    "usearthquake/ahp_dl.yml", "volcano/ahp_dl.yml", \
                                    "amazon/ahp_dl.yml"],
            "--model_config", ["stackoverflow/ahp.yml", "retweet/ahp.yml", \
                               "bookorder/ahp.yml", \
                               "taxi/ahp.yml", "taobao/ahp.yml", \
                               "usearthquake/ahp.yml", "volcano/ahp.yml", \
                               "amazon/ahp.yml"],
            "--n_training_steps", ["200000", "400000", "20000", "80000", "80000", "200000", "25000", "400000"],
            "--n_evaluation_steps", ["2000", "4000", "500", "800", "800", "2000", "250", "4000"],
            "--n_report_steps", ["2000", "4000", "4000", "800", "800", "2000", "250", "4000"],
            "-tb", ["32", "32", "8", "32", "32", "32", "32", "32"],
            "-eb", ["32", "32", "8", "32", "32", "32", "32", "32"],
            "--n_warmup_steps", ["40000", "80000", "4000", "16000", "16000", "40000", "5000", "80000"],
        ]
    }
}

syn_training_hyperparameter_list = {
    "file_name": "start.py",
    "single": [
        "--no_seed",
        "--dataloader_name", "generic",
        "--n_training_steps", "100000",
        "--n_evaluation_steps", "2000",
        "--n_report_steps", "2000",
        "-tb", "32",
        "-eb", "128",
        "--n_warmup_steps", "20000",
        "--model_name", "ahp",
        "--lr", "0.002",
        "--save_mode", "best",
        "--lr_sched",
        "--op_name", "AdamW",
        "--optim_config", "optimizer.yml",
        "--model_config", "syn/ahp.yml",
        "--n_cycles", "0.5",
        # "--wandb"
    ],
    "index":{
        'multiple':[
            "--dataset_name", ["hawkes_1_v2", "hawkes_2_v2", "poisson_v2", "self_correct_v2", "stationary_renewal_v2"],
        ]
    }
}

realworld_plot_hyperparameter_list = {
    "file_name": "start.py",
    "single": [
        "--seed", "32",
        "--model_name", "ahp",
        "--lr", "0.002",
        "--dataloader_name", "generic",
        "--figure_count", "1",
        # "--train",
        # "--evaluation",
        "--test",
        "--combine_used_and_current_dataloader_config",
        "--resolution", "200",
    ],
    'index': {
        'multiple':[
            "--used_dataloader_config", ["stackoverflow/ahp_dl.yml", "retweet/ahp_dl.yml", \
                                         "bookorder/ahp_dl.yml", \
                                         "taxi/ahp_dl.yml", "taobao/ahp_dl.yml", \
                                         "usearthquake/ahp_dl.yml", "volcano/ahp_dl.yml", \
                                         "amazon/ahp_dl.yml"],
            "--dataset_name", ["stackoverflow", "retweet", "bookorder", "taxi", "taobao", "usearthquake", "volcano", "amazon"],
            "--model_config", ["stackoverflow/ahp.yml", "retweet/ahp.yml", "bookorder/ahp.yml", \
                               "taxi/ahp.yml", "taobao/ahp.yml", \
                               "usearthquake/ahp.yml", "volcano/ahp.yml", \
                               "amazon/ahp.yml"],
            "--n_training_steps", ["200000", "400000", "20000", "80000", "80000", "200000", "25000", "400000"],
            "--dataloader_config", ["stackoverflow/plot.yml", "retweet/plot.yml", "bookorder/plot.yml", \
                                    "taxi/plot.yml", "taobao/plot.yml", \
                                    "usearthquake/plot.yml", "volcano/plot.yml", \
                                    "amazon/plot.yml"],
            "--used_batch_size", ["32", "32", "8", "32", "32", "32", "32", "32"],
        ]
    },
    "counting": {
        'index':{
            'multiple':[
                "--plot_type", ["intensity", "probability", "debug", "debug", "debug"],
                "--task_name", ['graph', 'graph', 'graph', 'mae_and_f1', 'mae_e_and_f1']
            ]
        }
    }
}

syn_plot_hyperparameter_list = {
    "file_name": "start.py",
    "single": [
        "--seed", "32",
        "--model_name", "ahp",
        "--lr", "0.002",
        "--dataloader_name", "generic",
        "--figure_count", "1",
        "--n_training_steps", "100000",
        # "--train",
        # "--evaluation",
        "--test",
        "--resolution", "200",
        "--used_batch_size", "32",
        "--dataloader_config", "syn/plot.yml",
        "--model_config", "syn/ahp.yml",
    ],
    'index': {
        'multiple':[
            "--dataset_name", ["hawkes_1_v2", "hawkes_2_v2", "poisson_v2", "self_correct_v2", "stationary_renewal_v2"],
        ]
    },
    "counting": {
        'index':{
            "multiple":[
                "--plot_type", ["intensity", "probability", "debug", "debug"],
                "--task_name", ['graph', 'graph', 'graph', 'spearman_and_l1']
            ]
        }
    }
}

training_hyperparameter = {
    'real': realworld_training_hyperparameter_list,
    'syn': syn_training_hyperparameter_list
}

plot_hyperparameter = {
    'real': realworld_plot_hyperparameter_list,
    'syn': syn_plot_hyperparameter_list
}