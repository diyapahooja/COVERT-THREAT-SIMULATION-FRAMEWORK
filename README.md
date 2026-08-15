# 🛡️ Covert Threat Simulation Framework

A Python-based cybersecurity simulation project designed to demonstrate how different suspicious activities can be simulated, logged, detected, and displayed through a simple security monitoring framework.

## 📌 Project Overview

The **Covert Threat Simulation Framework** is a command-line security simulation system.

It allows users to:

* Simulate normal user activity
* Simulate unauthorized login attempts
* Simulate hidden/sensitive file access
* Simulate malware activity
* Simulate brute-force login attacks
* Record system activities in log files
* Detect suspicious activities using predefined keywords
* Generate security alerts
* View system logs and alerts
* Display a security dashboard
* Demonstrate a basic user authentication system

> **Note:** This project is an educational simulation. It does not perform real malware attacks, unauthorized access, or real-world exploitation.

---

## 🎯 Objectives

The main objectives of this project are:

1. Understand the basic concept of threat simulation.
2. Demonstrate security event logging.
3. Identify suspicious activities from system logs.
4. Generate alerts when potential threats are detected.
5. Provide a simple security monitoring dashboard.
6. Understand how different modules can work together in a cybersecurity framework.

---

## 🧩 Features

### 1. Normal Activity Simulation

Simulates legitimate user behavior such as:

* Normal login
* Opening a browser
* Safely accessing files

These activities are recorded in the system logs.

### 2. Unauthorized Login Simulation

Simulates an unauthorized login attempt and records the event for monitoring.

### 3. Hidden File Access Simulation

Simulates suspicious access to sensitive or hidden files.

### 4. Malware Activity Simulation

Simulates suspicious malware-related activity for demonstration purposes.

### 5. Brute Force Attack Simulation

Simulates multiple failed login attempts and records them as a possible brute-force attack.

### 6. Threat Detection Engine

The detection module analyzes `logs.txt` and searches for suspicious keywords such as:

* Unauthorized
* Hidden
* Malware
* Suspicious
* Brute force
* Failed login

When a suspicious activity is found, an alert is generated.

### 7. Logging System

All simulated activities are stored in:

```text
logs.txt
```

### 8. Alert System

Detected threats are stored in:

```text
alerts.txt
```

### 9. Attack History

Simulated attacks are recorded in:

```text
attack_history.txt
```

### 10. System Dashboard

The dashboard displays:

* Total logged activities
* Total generated alerts
* Total simulated attacks

### 11. Authentication System

The project also contains a basic login demonstration.

**Demo credentials:**

```text
Username: admin
Password: admin123
```

---

## 🏗️ Project Structure

```text
CovertThreatSimulation/
│
├── main.py
├── attack_module.py
├── detection_module.py
├── monitoring_module.py
├── dashboard_module.py
├── utils.py
├── README.md
└── .gitignore
```

### Module Description

| File                   | Description                                                    |
| ---------------------- | -------------------------------------------------------------- |
| `main.py`              | Main program and menu system                                   |
| `attack_module.py`     | Simulates different security threats                           |
| `detection_module.py`  | Detects suspicious activities from logs                        |
| `monitoring_module.py` | Records system activities with timestamps                      |
| `dashboard_module.py`  | Displays system statistics                                     |
| `utils.py`             | Terminal colors, banner, screen clearing and loading animation |
| `README.md`            | Project documentation                                          |
| `.gitignore`           | Prevents unnecessary/generated files from being uploaded       |

---

## 🔄 System Workflow

```text
User
  │
  ▼
Main Menu
  │
  ├── Normal Activity
  │
  ├── Unauthorized Login
  │
  ├── Hidden File Access
  │
  ├── Malware Activity
  │
  └── Brute Force Attack
          │
          ▼
    Monitoring Module
          │
          ▼
       logs.txt
          │
          ▼
    Detection Engine
          │
          ▼
     Threat Detected
          │
          ▼
      alerts.txt
          │
          ▼
      Dashboard
```

---

## ⚙️ Technologies Used

* **Python 3**
* File Handling
* Functions and Modules
* Exception Handling
* String Processing
* Time and Date Handling
* Command-Line Interface (CLI)

---

## 💻 Requirements

Make sure Python 3 is installed on your system.

Check Python installation:

```bash
python --version
```

or:

```bash
python3 --version
```

No external Python libraries are required for this project.

---

## 🚀 How to Run

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd CovertThreatSimulation
```

### Step 3: Run the Program

```bash
python main.py
```

On Linux/Kali Linux, you can also use:

```bash
python3 main.py
```

---

## 🖥️ Main Menu

After running the program, the following options are available:

```text
1. Simulate Normal Activity
2. Simulate Unauthorized Login
3. Simulate Hidden File Access
4. Simulate Malware Activity
5. Simulate Brute Force Attack
6. Run Threat Detection
7. User Authentication System
8. View Logs
9. View Alerts
10. System Dashboard
11. Exit
```

---

## 🧪 Example Demonstration

For example, select:

```text
4. Simulate Malware Activity
```

The system records the activity in `logs.txt`.

Then select:

```text
6. Run Threat Detection
```

The detection engine analyzes the logs and generates a security alert.

You can then select:

```text
9. View Alerts
```

to see the detected threat.

Finally, select:

```text
10. System Dashboard
```

to view the overall security statistics.

---

## 📂 Generated Files

The application automatically creates the following files while running:

```text
logs.txt
alerts.txt
attack_history.txt
```

These files contain runtime information and should generally not be committed to the GitHub repository.

---

## 🔐 Security Note

This project is developed strictly for **educational and cybersecurity learning purposes**.

The simulated attack functions do not perform actual attacks. They only generate artificial security events so that logging and threat-detection concepts can be demonstrated safely.

---

## 👥 Project Type

**Cybersecurity / Information Security Project**

### Main Concepts

* Threat Simulation
* Security Monitoring
* Log Analysis
* Threat Detection
* Alert Generation
* Authentication
* Incident Monitoring

---

## 📈 Future Improvements

Possible future enhancements include:

* Real-time monitoring
* Graphical user interface
* Database-based logging
* More advanced threat-detection rules
* Machine-learning-based anomaly detection
* User role management
* Email/security notifications
* Improved dashboard with charts
* Encrypted log storage

---
## 👩‍💻 Authors
Diya Pahooja


## ⭐ Acknowledgement

Developed as an **Information Security / Cybersecurity academic project** to demonstrate fundamental security monitoring and threat-detection concepts.
