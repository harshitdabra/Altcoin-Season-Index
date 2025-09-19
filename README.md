Installation & Setup

Prerequisites

* Python 3.8+
* pip (Python package manager)

Steps

1. Clone or navigate to the project directory
   cd altcoin-season-app

2. Create a virtual environment (recommended)
   python -m venv venv

3. Activate the virtual environment

   * On Windows:
     venv\Scripts\activate
   * On macOS/Linux:
     source venv/bin/activate

4. Install dependencies
   pip install -r requirements.txt

5. Run the application
   python app.py

6. Open your browser and visit
   [http://localhost:5000](http://localhost:5000)



Altcoin Season Index Gauge

The radial gauge shows the current altcoin season:

* 0–25 → Strong Bitcoin Season (Red)
* 25–50 → Bitcoin Season (Yellow)
* 50–75 → Altcoin Season (Blue)
* 75–100 → Strong Altcoin Season (Green)
