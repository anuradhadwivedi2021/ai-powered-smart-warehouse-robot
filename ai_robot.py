from dotenv import load_dotenv
from cyberwave import Cyberwave
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import time

# Load API key
load_dotenv()

# Training dataset
training_commands = [
    "rotate right",
    "turn right",
    "move robot right",
    "rotate to the right",

    "rotate left",
    "turn left",
    "move robot left",
    "rotate to the left",

    "open gripper",
    "open the robot gripper",
    "release the package",
    "open the claw",

    "close gripper",
    "close the robot gripper",
    "grab the package",
    "close the claw",

    "raise the arm",
    "lift the arm",
    "move arm up",
    "raise robot shoulder",

    "lower the arm",
    "move arm down",
    "bring the arm down",
    "lower robot shoulder",

    "return to center",
    "reset robot",
    "go to home position",
    "return to neutral"
]

training_labels = (
    ["right"] * 4 +
    ["left"] * 4 +
    ["open"] * 4 +
    ["close"] * 4 +
    ["up"] * 4 +
    ["down"] * 4 +
    ["reset"] * 4
)

# Train Machine Learning model
vectorizer = TfidfVectorizer(ngram_range=(1, 2))

X = vectorizer.fit_transform(training_commands)

model = LogisticRegression(C=10, max_iter=1000)
model.fit(X, training_labels)

print("Machine Learning model trained!")

# Connect Cyberwave robot
cw = Cyberwave()
cw.affect("playground")

robot = cw.twin(
    twin_id="44378a19-81e7-43df-917c-e66c0b744e9a"
)

# Robot actions
actions = {
    "right": {"shoulder_pan": 0.5},
    "left": {"shoulder_pan": -0.5},
    "open": {"gripper": 0.8},
    "close": {"gripper": 0.0},
    "up": {"shoulder_lift": 0.5},
    "down": {"shoulder_lift": 0.0},
    "reset": {
        "shoulder_pan": 0.0,
        "shoulder_lift": 0.0,
        "elbow_flex": 0.0,
        "wrist_flex": 0.0,
        "wrist_roll": 0.0,
        "gripper": 0.0
    }
}

print("\n====================================")
print("AI POWERED WAREHOUSE ROBOT")
print("Robot connected successfully!")
print("Enter one English command at a time.")
print("Type exit to stop.")
print("====================================")

try:
    while True:

        command = input("\nEnter AI command: ").strip().lower()

        if command in ["exit", "quit", "stop"]:
            print("AI Robot stopped.")
            break

        if not command:
            continue

        # Reject negative or combined commands
        blocked_words = {
            "not", "don't", "never", "and", "then", "but"
        }

        if blocked_words.intersection(command.split()):
            print("Please enter one simple action.")
            continue

        # Convert text into ML features
        command_vector = vectorizer.transform([command])

        # Predict command
        probabilities = model.predict_proba(command_vector)[0]
        confidence = float(max(probabilities))

        prediction = model.predict(command_vector)[0]

        print("AI Prediction:", prediction)
        print(f"Model confidence: {confidence * 100:.2f}%")

        # Reject unfamiliar commands
        if command_vector.nnz == 0 or confidence < 0.40:
            print("Unknown command. Please try again.")
            continue

        # Execute robot movement
        robot.set_joints(actions[prediction])

        time.sleep(2)

        print("Movement command sent!")
        print("Joint positions:", robot.get_joints())

finally:
    cw.disconnect()