"""Generated-module contract for source-declared Qutes circuit parameters."""
from qutes.experiments import Experiment
from qutes.parameters import ExpressionStep
from qutes.runtime import ResultLayout, result_from_data


def validate_metadata(metadata):
    if metadata.get("artifact_schema") != 6 or metadata.get("language_version") != "0.5":
        raise ValueError("unsupported parameterized Qutes artifact; rebuild the source with 'qutes build'")


def experiment_from_metadata(factory, metadata):
    validate_metadata(metadata)
    layout = ResultLayout(result_from_data(metadata["result_layout"]), metadata)
    steps = tuple(ExpressionStep.from_data(step) for step in metadata["parameter_steps"])
    return Experiment(factory, layout, steps)
