
🛡️ DocRisk – AI Governance & Risk Checker

An AI governance screening tool that analyzes policy documents against 12 governance controls using evidence-based text analysis.

📌 Project Overview

DocRisk helps identify governance-related evidence and potential documentation gaps in AI policy documents.

It analyzes uploaded documents, extracts relevant evidence, checks whether quotations are grounded in the original document, and generates structured findings and recommendations.

Note: DocRisk is an educational screening tool, not a legal compliance certification system.

✨ Features

Analysis against 12 AI governance controls

Document upload: TXT, MD, PDF and DOCX

Rules-based evidence detection

Source-grounded evidence verification

Governance findings and recommendations

Interactive Streamlit dashboard

Governance and severity charts

PDF, CSV and JSON report generation

Automated testing and evaluation

🧩 Governance Controls

Accountability and ownership

Human oversight

Privacy and personal data

Security and access control

Data quality and provenance

Bias and fairness

Transparency and explainability

Risk assessment and impact analysis

Monitoring and incident response

Third-party and vendor management

Documentation and recordkeeping

Lifecycle review and change management

🛠️ Technologies Used

Python

Streamlit

Scikit-learn

Pandas / NumPy

TF-IDF

PyPDF

Python-docx

ReportLab

Pytest

📂 Project Structure

docrisk_project/
├── src/
│   └── docrisk/
├── tests/
├── scripts/
├── sample_policies/
├── README.md
├── pyproject.toml
└── .gitignore

⚙️ Installation

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL
cd docrisk_project

Create a virtual environment:

python -m venv .venv

Activate it on Windows PowerShell:

.venv\Scripts\Activate.ps1

Install the project:

python -m pip install --upgrade pip
pip install -e ".[dev,ui]"

🚀 Run the Application

streamlit run src/docrisk/streamlit_app.py

Open the local Streamlit URL displayed in your terminal.

🧪 Run Tests

pytest -v

📊 Evaluation

The initial synthetic benchmark produced:

Metric

Result

Samples

12

Micro accuracy

99.31%

Micro precision

92.31%

Micro recall

100%

Quote grounding rate

100%

These results are based on a small, synthetic sample dataset and should not be interpreted as real-world performance guarantees.
## Dashboard Preview

### Screenshot 1 – Dashboard Overview
![DocRisk Dashboard Overview](screenshots/docrisksample1.png)

### Screenshot 2 – Analysis Results
![DocRisk Analysis Results](screenshots/docrisksample2.png)

🔐 Privacy and Security

Use synthetic or authorized documents.

Avoid uploading confidential or personally identifiable information.

Uploaded documents are processed locally by this application.

Temporary files created during analysis are deleted afterward.

Review third-party dependencies and their licences before deployment.

⚠️ Limitations

The current application uses rules-based screening.

Results depend on document wording and the available governance rules.

Missing evidence does not necessarily mean non-compliance.

Findings require human review.

LLM integration requires a separately configured compatible client.

🎯 Future Improvements

Advanced NLP-based evidence extraction

Improved risk classification

More extensive evaluation datasets

Enhanced privacy and security controls

Additional reporting and visualization capabilities

👩‍💻 Author

Developed as an AI governance and responsible AI learning project.

About the Developer

Developed as an academic and portfolio project by an M.Tech final-year student specializing in Computer Science and Engineering (CSE), with a background in Data Science.

Areas of Interest:

Artificial Intelligence and Machine Learning

Data Science and Analytics

Responsible AI and AI Governance

Python Development

Project: DocRisk – AI Governance & Risk Checker

📄 Disclaimer

DocRisk is intended for educational and research purposes. It does not provide legal advice, professional compliance certification, or guarantees of regulatory compliance.