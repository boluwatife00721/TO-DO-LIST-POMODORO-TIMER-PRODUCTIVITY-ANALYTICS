````markdown
# FocusFlow — To-Do List + Pomodoro Timer + Productivity Analytics

FocusFlow is a cross-platform Python desktop application that helps you manage tasks, run Pomodoro timers, and analyze your productivity with both static and interactive visualizations.

Features
- Create, edit, and delete tasks (title, description, estimated time, tags, priority)
- Pomodoro timer integrated with tasks (work, short break, long break, cycles)
- Automatic time-logging per task and session
- Productivity analytics (time spent, completion rate, streaks, heatmap)
- Static Matplotlib/Seaborn plots and interactive Plotly charts
- Save/load tasks and analytics (CSV) and export charts (PNG, HTML)
- User-friendly PyQt GUI with embedded Matplotlib plots
- Double-click to run: `main.py` launches the app
- Sample data included in `/data/sample_tasks.csv`
- Small demo GIF in `/assets/demo.gif`

Repository structure
YourAppName/
├── README.md
├── main.py
├── requirements.txt
├── assets/
│   ├── demo.gif
│   └── icon.png
├── data/
│   └── sample_tasks.csv
├── src/
│   ├── __init__.py
│   ├── app.py
│   ├── data_manager.py
│   ├── timer.py
│   ├── analytics.py
│   ├── plots.py
│   └── utils.py
├── docs/
│   └── user_manual.md
├── report.pdf
└── LICENSE

Installation (recommended: use a virtual environment)
1. Clone the repository:
   git clone https://github.com/<your-username>/FocusFlow.git
2. Enter the folder:
   cd FocusFlow
3. Create and activate a virtual environment (optional but recommended):
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS / Linux:
   source venv/bin/activate
4. Install dependencies:
   pip install -r requirements.txt
5. Run the app:
   python main.py
   (Double-click main.py also works on most systems if .py is associated)

Quick start
- Load the sample dataset from data/sample_tasks.csv via File → Load Tasks
- Add a task, select it, and press "Start Pomodoro" to begin a session
- After sessions, open Analytics to view static and interactive charts

User manual
- A detailed user manual is available in docs/user_manual.md and as a downloadable PDF `report.pdf`.

Assets
- icons and a short demo GIF are in the assets/ folder.

License
- MIT License (see LICENSE)

Notes
- This project uses Python 3.8+ and the following libraries: PyQt5, pandas, numpy, matplotlib, seaborn, plotly, scipy.
- If you plan to package the app into an executable, consider using PyInstaller.
