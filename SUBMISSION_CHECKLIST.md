# Option 1 project checklist

Use this list while completing the eight graded tasks.

## Task 1 - Repository

- Confirm the root contains `static/`, `templates/`, and the project files.
- Required historical screenshot name: `1_folder_structure.png`.

## Task 2 - Emotion detection function

```bash
python
>>> from EmotionDetection import emotion_detector
>>> emotion_detector("I love this new technology.")
```

- Screenshot names: `2a_emotion_detection.png`, `2b_application_creation.png`.

## Task 3 - Formatted output

```python
emotion_detector("I am so happy I am doing this")
```

- Confirm `dominant_emotion` is `joy`.
- Screenshot names: `3a_output_formatting.png`, `3b_formatted_output_test.png`.

## Task 4 - Package

```python
from EmotionDetection import emotion_detector
emotion_detector("I hate working long hours")
```

- Confirm `dominant_emotion` is `anger`.
- Screenshot names: `4a_packaging.png`, `4b_packaging_test.png`.

## Task 5 - Unit tests

```bash
python -m unittest test_emotion_detection.py -v
```

- All five tests must pass.
- Screenshot names: `5a_unit_testing.png`, `5b_unit_testing_result.png`.

## Task 6 - Flask deployment

```bash
python server.py
```

- Open `http://localhost:5000`.
- Test: `I think I am having fun`.
- Screenshot names: `6a_server.png`, `6b_deployment_test.png`.

## Task 7 - Error handling

- Submit an empty input.
- Confirm the page displays `Invalid text! Please try again!`.
- Screenshot names: `7a_error_handling_function.png`, `7b_error_handling_server.png`, `7c_error_handling_interface.png`.

## Task 8 - Static analysis

```bash
pylint server.py
```

- Target score: `10.00/10`.
- Screenshot names: `8a_server_modified.png`, `8b_static_code_analysis.png`.

## Final Git commands

```bash
git add .
git commit -m "Complete Watson NLP emotion detector final project"
git push
```
