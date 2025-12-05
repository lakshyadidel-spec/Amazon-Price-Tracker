Amazon Price Tracker & Dashboard

A fully automated Python tool that tracks product prices on Amazon and visualizes the data on a live interactive dashboard.
#Features
- Live Tracking: Scrapes real-time product prices using Selenium.
- Data Logging: Saves price history automatically to a CSV file.
- Interactive Dashboard: Visualizes price trends (High/Low/Current) using Streamlit.
- Bot Detection Bypass: Uses custom headers to run smoothly on Amazon.

#Tech Stack
- Python (Core Logic)
- Selenium (Web Scraping)
- Streamlit (Frontend Dashboard)
- Pandas (Data Management)

#How to Run
1. Install the required tools:
   pip install -r requirements.txt
2. Run the tracker (to fetch data):
   python main.py
3. Launch the dashboard:
   streamlit run dashboard.py 
