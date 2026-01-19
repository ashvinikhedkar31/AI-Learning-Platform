# AI-Learning-Platform
Question and Answer data for test and exam module



#Project Structure

Project/
│
├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── services/
│   │   └── utils/
│   ├── run.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   └── package.json
│
└── README.md

#Installation And Setup 

python --version
node --version
npm --version

#Backend Setup

cd backend
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # Mac/Linux

pip install -r requirements.txt
python run.py

#Frontend Setup

cd frontend
npm install
npm start


