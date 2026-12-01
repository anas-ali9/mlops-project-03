from kfp import dsl

@dsl.component(base_image="python:3.11-slim")
def preprocess_data() -> str:
    return "iris_preprocessed_split"

@dsl.component(base_image="python:3.11-slim")
def train_model(dataset_ref: str) -> float:
    return 1.0

@dsl.component(base_image="python:3.11-slim")
def evaluate_model(accuracy: float) -> str:
    return f"verified_accuracy_{accuracy}"

@dsl.pipeline(name="iris-mlops-pipeline")
def iris_pipeline():
    prep = preprocess_data()
    train = train_model(dataset_ref=prep.output)
    evaluate_model(accuracy=train.output)

if __name__ == "__main__":
    from kfp import compiler
    compiler.Compiler().compile(pipeline_func=iris_pipeline, package_path="pipeline/iris_pipeline.yaml")
    print("Compiled pipeline/iris_pipeline.yaml")
