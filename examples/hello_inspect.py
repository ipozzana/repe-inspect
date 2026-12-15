from inspect_ai import Task, task
from inspect_ai.dataset import Sample
from inspect_ai.scorer import includes
from inspect_ai.solver import generate


@task
def hello():
    return Task(
        dataset=[
            Sample(input="What is the capital of France? Answer in one word.", target="Paris"),
            Sample(input="What is 2 + 3? Answer with a number only.", target="5"),
            Sample(input="What colour is the sky on a clear day? Answer in one word.", target="blue"),
        ],
        solver=generate(),
        scorer=includes(),
    )
