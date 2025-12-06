from pipeline_el import run_el_pipeline
from transform import run_transform

if __name__ == "__main__":
    print("=====Running EL step=======")
    run_el_pipeline()
    print("=====Running Transform step=======")
    run_transform()