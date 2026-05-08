from src.predictor import Predictor
from src.ui import PlantDiseaseUI
def main():
    predictor = Predictor()
    ui = PlantDiseaseUI(predictor)
    ui.run()

if __name__ == "__main__":
    main()