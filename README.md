# Machine Learning Projects

A collection of Python projects covering classic machine learning, natural language processing, computer vision, and generative AI. Each folder is a separate project; the notebooks in the root are short, single-topic exercises.

## Projects

### Computer vision

| Project | What it does | Main tools |
|---|---|---|
| [exerscise_app](exerscise_app) | Flask web app that counts exercise reps from a webcam and looks up exercise details, images, and tutorial videos | Flask, MediaPipe, OpenCV, Gemini |
| [Exercise_Monitoring_System_1](Exercise_Monitoring_System_1) | Earlier notebook version of the exercise monitor, plus ExerciseDB lookup scripts | MediaPipe, OpenCV |
| [Virtual_Calculator](Virtual_Calculator) | Draw a maths problem in the air with your finger and have Gemini solve it | MediaPipe, OpenCV, Gemini |
| [Face-recognition-Attendance-System-Project](Face-recognition-Attendance-System-Project) | Captures face images from a webcam and prepares them for a face recognition model | OpenCV, Keras |
| [Finding_phone](Finding_phone) | Trains a YOLOv8 model to detect phones and runs it on a webcam | Ultralytics YOLO, OpenCV |
| [Face Blur.ipynb](Face%20Blur.ipynb) | Detects and blurs faces in a live webcam feed | cvzone, OpenCV |

### Natural language processing

| Project | What it does | Main tools |
|---|---|---|
| [ATS_checker](ATS_checker) | Scores a PDF resume and flags spelling errors | PyMuPDF, SymSpell, NLTK |
| [resume_summarizer](resume_summarizer) | Extracts structured details from PDF resumes with a local LLM and saves them to CSV | Streamlit, Ollama, pypdf |
| [Mail Spam Detection](Mail%20Spam%20Detection) | Classifies emails as spam or not spam | scikit-learn (Naive Bayes) |
| [SMS_Spam(NB)](SMS_Spam%28NB%29) | Classifies text messages as spam or not spam | scikit-learn (Naive Bayes), NLTK |
| [Sentimental Analysis](Sentimental%20Analysis%20%28Linear%20discriminant%20Analysis%29.ipynb) | Labels short sentences as positive or negative, using a small hand-written dataset | scikit-learn (LDA), NLTK |

### Regression and classification notebooks

These datasets are not in the repo. Put the CSV files next to the notebook before running it.

| Notebook | Algorithm | Files needed |
|---|---|---|
| [Car Price Detection](Car%20Price%20Detection%20%28polynomial%20Regression%29.ipynb) | Polynomial regression | `car_price_prediction.csv` |
| [Diabetes Prediction](Diabetes%20Prediction%20%28Logistic%20Regression%29.ipynb) | Logistic regression | `diabetes.csv` |
| [Predicting House Prices](Predicting%20House%20Prices%20%28Linear%20Regression%29.ipynb) | Linear regression | `HousingData.csv` |
| [Predicting Wine Quality](Predicting%20Wine%20Quality%20%28Ridge%20and%20Lasso%20Regression%29.ipynb) | Ridge and lasso regression | `WineQT.csv` |
| [Predicting Disease](Predicting%20Disease%20%28Elastic%20Net%20Regression%29.ipynb) | Elastic net regression | `dataset.csv`, `Symptom-severity.csv`, `symptom_Description.csv`, `symptom_precaution.csv` |

### Desktop and web apps

| Project | What it does | Main tools |
|---|---|---|
| [draw_floorplan](draw_floorplan) | Generates room floor plans with doors and windows. Earlier versions are in `old/` and `new/` | Tkinter, OpenCV, Pillow |
| [loan_eligibility_checker](loan_eligibility_checker) | Web app that checks eligibility for home, personal, vehicle, educational, and business loans using fixed rules | Flask |
| [BMI_Calculator](BMI_Calculator) | Works out your body mass index and category. Has a console version and a desktop version | Tkinter |
| [Riddler_Chatbot.py](Riddler_Chatbot.py) | Simple question-and-answer chatbot. Needs a `knowledge.json` file, which is not in the repo | Tkinter |

## Getting started

You need Python and, for the computer vision projects, a webcam.

```bash
git clone https://github.com/Prasannavij/Machine-Learning-Projects.git
cd Machine-Learning-Projects
python -m venv .venv
```

Activate the environment with `.venv\Scripts\activate` on Windows, or `source .venv/bin/activate` on macOS and Linux. Then install the packages for the project you want:

| Project | Install |
|---|---|
| Root notebooks | `pip install notebook pandas numpy scikit-learn matplotlib seaborn nltk` |
| Face Blur | `pip install notebook opencv-python cvzone mediapipe` |
| Spam detection (both) | `pip install notebook pandas scikit-learn nltk` |
| ATS_checker | `pip install notebook pandas nltk pymupdf symspellpy requests` |
| resume_summarizer | `pip install streamlit ollama pypdf pandas` |
| exerscise_app, Exercise_Monitoring_System_1 | `pip install notebook flask requests google-generativeai mediapipe opencv-python` |
| Virtual_Calculator | `pip install -r Virtual_Calculator/virtual_calc/requirements.txt` |
| Face recognition | `pip install notebook opencv-python numpy scikit-learn tensorflow` |
| Finding_phone | `pip install notebook ultralytics opencv-python` |
| draw_floorplan | `pip install opencv-python numpy pillow` |
| loan_eligibility_checker | `pip install flask` |
| BMI_Calculator | Nothing extra |

## Running the apps

Run each app from inside its own folder, because the scripts use relative file paths.

| Project | Folder | Command |
|---|---|---|
| exerscise_app | `exerscise_app` | `python app.py` |
| Virtual_Calculator | `Virtual_Calculator/virtual_calc` | `python main.py` |
| resume_summarizer | `resume_summarizer` | `streamlit run app.py` |
| draw_floorplan | `draw_floorplan` | `python main.py` |
| loan_eligibility_checker | `loan_eligibility_checker` | `python loan.py` |
| BMI_Calculator (desktop) | `BMI_Calculator` | `python "BMI using tKinter.py"` |
| BMI_Calculator (console) | `BMI_Calculator` | `python "BMI Project.py"` |

Open notebooks with `jupyter notebook`.

Notes:

- **Virtual_Calculator** opens camera `1`. If you only have one webcam, change `cv2.VideoCapture(1)` to `cv2.VideoCapture(0)` in `main.py`.
- **resume_summarizer** needs [Ollama](https://ollama.com) running locally with the model downloaded: `ollama pull gemma3`.
- **ATS_checker** needs your own resume. Set `pdf_filename` in `main.ipynb` to your PDF, or use the included `sample.pdf`.
- **Finding_phone** does not include its training images or trained weights. Update the paths in `data.yaml` and `main.ipynb` to your own.

## API keys

Keys are read from environment variables. Never commit them.

| Variable | Used by |
|---|---|
| `GEMINI_API_KEY` | exerscise_app, Virtual_Calculator |
| `RAPIDAPI_KEY` (ExerciseDB) | exerscise_app, Exercise_Monitoring_System_1 |
| `YOUTUBE_API_KEY` | exerscise_app |
| `PEXELS_API_KEY` | exerscise_app |
| `FLASK_SECRET_KEY` (optional) | exerscise_app |

Set a key for the current terminal before starting the app:

```powershell
$env:GEMINI_API_KEY = "your-key"
```

```bash
export GEMINI_API_KEY="your-key"
```

## Credits

The face recognition project started from [Vatshayan/Face-recognition-Attendance-System-Project](https://github.com/Vatshayan/Face-recognition-Attendance-System-Project).
