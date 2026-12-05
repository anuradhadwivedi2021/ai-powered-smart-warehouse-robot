
# 🤖 AI-Powered Smart Warehouse Robot

An intelligent warehouse sorting prototype integrating Artificial Intelligence, Machine Learning, Natural Language Processing, Robotics and Digital Twin technology using the Cyberwave platform.

Developed during **Build with Cyberwave: The Physical AI Workshop — Pune Chapter**.

---

## 📌 Project Overview

This project demonstrates how AI-powered systems can interact with virtual robotic environments.

The system accepts natural language commands, identifies package categories using a trained Machine Learning model, determines sorting destinations, sends robotic movement commands and updates virtual package positions through the Cyberwave API.

---

## 🎯 Project Objectives

- Explore Physical AI and Robotics
- Integrate Machine Learning with robotic systems
- Implement natural language command recognition
- Automate virtual warehouse sorting
- Understand Digital Twin technology
- Develop an intelligent warehouse automation prototype

---

## 🚀 Key Features

- SO-100 virtual robotic arm
- Digital Twin simulation
- Six-joint keyboard control
- Automated robotic movement sequences
- Natural language command processing
- Machine Learning-based text classification
- Prediction confidence calculation
- Colour-based package sorting
- Cyberwave API integration
- Invalid command validation
- Warehouse reset functionality

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.10 | Core programming |
| Cyberwave SDK | Robot and environment integration |
| Scikit-learn | Machine Learning |
| TF-IDF | NLP feature extraction |
| Logistic Regression | Command classification |
| Python-dotenv | Environment variable management |
| Digital Twin | Virtual robotic representation |
| Playground Physics | Robot simulation |
| VS Code | Development environment |
| Git & GitHub | Version control |

---

## 🧠 System Architecture

```mermaid
flowchart TD
    A[User Natural Language Command] --> B[NLP Processing]
    B --> C[TF-IDF Vectorization]
    C --> D[Logistic Regression Model]
    D --> E[Package Classification]
    E --> F[Sorting Decision]
    F --> G[Cyberwave API]
    G --> H[SO-100 Robot Movement]
    G --> I[Virtual Package Relocation]
    H --> J[Sorting Demonstration]
    I --> J
```

---

## 📦 Warehouse Sorting Logic

| Package | Destination |
|---|---|
| 🔴 Red Package | Dispatch Zone |
| 🔵 Blue Package | Storage Zone |
| 🟢 Green Package | Packing Zone |

The Machine Learning model classifies user instructions and selects the appropriate package category. A predefined routing system determines the destination.

---

## 💬 Supported AI Commands

```text
Sort red package
Move blue package to storage
Send green package to packing
```

Additional robotic control commands available in `ai_robot.py`:

```text
Rotate right
Turn left
Open the gripper
Close the gripper
Raise the arm
Lower the arm
Reset robot
```

System commands:

```text
reset
exit
```

---

## 📂 Project Structure

```text
ai-powered-smart-warehouse-robot/
│
├── ai_robot.py
├── ai_sorting.py
├── final_robot.py
├── smart_warehouse.py
├── warehouse_robot.py
├── setup_warehouse.py
├── test_connection.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 📄 File Description

| File | Description |
|---|---|
| test_connection.py | Cyberwave API connection testing |
| warehouse_robot.py | Automated robotic movement |
| ai_robot.py | ML-based robot command recognition |
| setup_warehouse.py | Virtual warehouse configuration |
| ai_sorting.py | Rule-based package sorting |
| smart_warehouse.py | NLP-based virtual package sorting |
| final_robot.py | Integrated AI and robotics demonstration |
| requirements.txt | Project dependencies |
| .gitignore | Excludes private and temporary files |

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/anuradhadwivedi2021/ai-powered-smart-warehouse-robot.git

cd ai-powered-smart-warehouse-robot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure Cyberwave API credentials

Create a `.env` file in the project root:

```env
CYBERWAVE_API_KEY=your_api_key_here
```

Create your API token using the Cyberwave platform:

https://cyberwave.com

**Never commit or publish your API key.**

### 6. Configure the Cyberwave environment

- Create a Cyberwave environment.
- Add an SO-100 robotic arm.
- Create three coloured cube packages.
- Enable Playground simulation.
- Replace the environment path and robot UUID in the Python scripts with your own values.
- Ensure the package names match the names used in the scripts.

### 7. Test the connection

```bash
python test_connection.py
```

### 8. Run the integrated project

```bash
python final_robot.py
```

---

## 📊 Machine Learning Approach

The project uses supervised Machine Learning for natural language command classification.

### Algorithm

Logistic Regression

### Feature Extraction

TF-IDF Vectorization with unigram and bigram features.

### Processing Workflow

1. Accept the user's English instruction.
2. Validate the instruction.
3. Convert text into numerical features.
4. Predict the command category.
5. Calculate prediction confidence.
6. Select the corresponding robotic action.
7. Execute the virtual demonstration through Cyberwave.

The models are trained using small, predefined command datasets.

Prediction confidence does not represent overall model accuracy. Further evaluation using independent test datasets is required.

---

## 🏭 Potential Real-World Applications

- Smart warehouse automation
- E-commerce fulfilment centres
- Manufacturing industries
- Industrial robotics
- Automated packaging systems
- Intelligent inventory management
- Logistics and distribution centres

---

## 📈 Project Development Status

- [x] Cyberwave API integration
- [x] Digital Twin setup
- [x] Virtual robotic arm control
- [x] Keyboard-based teleoperation
- [x] Automated movement sequences
- [x] Natural Language Processing
- [x] Machine Learning model integration
- [x] Colour-based sorting logic
- [x] Virtual package relocation
- [x] Integrated AI sorting demonstration
- [ ] Professional control dashboard
- [ ] Computer Vision integration
- [ ] Automatic visual colour detection
- [ ] Autonomous robotic grasping
- [ ] Physics-based pick-and-place
- [ ] Real-world robot deployment

---

## ⚠️ Current Limitations

This project is an educational Physical AI prototype.

The robotic movement sequences demonstrate automated joint control, while package relocation is performed through the Cyberwave environment API.

The current implementation does not perform fully autonomous physical grasping, camera-based object recognition or physics-based package handling.

---

## 🔮 Future Enhancements

- Streamlit-based intelligent control dashboard
- OpenCV colour and object detection
- Real-time camera integration
- Advanced Machine Learning models
- Autonomous pick-and-place operations
- MuJoCo physics simulation
- Real-time warehouse monitoring
- Inventory management integration
- Physical robot deployment

---

## 👩‍💻 Developer

**Anuradha Dwivedi**

MCA — Artificial Intelligence & Machine Learning

Interests:

- Artificial Intelligence
- Machine Learning
- Physical AI
- Robotics
- Python Development
- Intelligent Automation

GitHub: https://github.com/anuradhadwivedi2021

---

## 🤝 Acknowledgements

Special thanks to:

- Cyberwave
- Cyberwave Pune Chapter
- Build with Cyberwave: The Physical AI Workshop
- The Physical AI developer community

---

## ⭐ Support

If you find this project useful, consider giving this repository a star.

---

**Built with Python, Machine Learning, Robotics and Physical AI.**
