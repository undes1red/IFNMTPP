'''
TPPTrainerArgument and TPPPlotterArguments are argument parser for model training and model evaluation
You need Trainer_postprocess() and Plotter_postprocess() to postprocess the arguments.

TPPTrainer and TPPPlotter handles the main process of training and evaluation.

TaskHost needs this file to start required tasks. Please, do not modify the content of this file.
'''

from src.TPP.trainer_arguments import TPPTrainerArguments, Trainer_postprocess
from src.TPP.evaluator_arguments import TPPEvaluatorArguments, Evaluator_postprocess

from src.TPP.trainer import TPPTrainer
from src.TPP.evaluator import TPPEvaluator


pytorch_version_warnings = {
    '==1.4.0': [
'''
It is known that several learning rate schedulers shipped by PyTorch 1.4.0 are buggy and fail to run. Please update PyTorch to 1.5.0 or above.
Detailed information is available at https://github.com/pytorch/pytorch/issues/36313
'''.replace("\n", ""), 'stop'],
}