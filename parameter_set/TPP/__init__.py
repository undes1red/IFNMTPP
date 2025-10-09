# AHP
from parameter_set.TPP.ahp_parameter_set import training_hyperparameter as ahpps_t
from parameter_set.TPP.ahp_parameter_set import plot_hyperparameter as ahpps_p

# FullyNN 
from parameter_set.TPP.fullynn_parameter_set import training_hyperparameter as fps_t
from parameter_set.TPP.fullynn_parameter_set import plot_hyperparameter as fps_p

# Transformer Hawkes Process(THP)
from parameter_set.TPP.thp_parameter_set import training_hyperparameter as thp_t
from parameter_set.TPP.thp_parameter_set import plot_hyperparameter as thp_p

# Marked_LogNormMix
from parameter_set.TPP.marked_lognormmix_parameter_set import training_hyperparameter as mifl_t
from parameter_set.TPP.marked_lognormmix_parameter_set import plot_hyperparameter as mifl_p

# Self-attentive Hawkes Process(SAHP)
from parameter_set.TPP.sahp_parameter_set import training_hyperparameter as sahp_t
from parameter_set.TPP.sahp_parameter_set import plot_hyperparameter as sahp_p

# Integration-free Neural Marked Temporal Point Processes (IFNMTPP)
from parameter_set.TPP.ifn_parameter_set import training_hyperparameter as ifcps_t
from parameter_set.TPP.ifn_parameter_set import plot_hyperparameter as ifcps_p


plot_parameter_set = {
    'ahp': {'train': ahpps_t, 'evaluate':ahpps_p},
    'fullynn': {'train': fps_t, 'evaluate': fps_p},
    'thp': {'train': thp_t, 'evaluate': thp_p},
    'marked_lognormmix': {'train': mifl_t, 'evaluate': mifl_p},
    'sahp': {'train': sahp_t, 'evaluate': sahp_p},
    'ifnmtpp': {'train': ifcps_t, 'evaluate': ifcps_p},
}

def parameter_retriver(opt):
    model_parameter_set = plot_parameter_set[opt.model]
    required_parameter_set = model_parameter_set[opt.script_type][opt.dataset]
    
    return required_parameter_set
    