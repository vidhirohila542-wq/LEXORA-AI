# LEXORA AI — Premium UI Phase
A multi-page, dark neon interface prototype for an Indian legal intelligence platform.

## Pages
Home, Dashboard, Case Analysis, Judgment Library, Legal Research, Argument Studio, Case Timeline, Reports, AI Assistant.

## Important prototype limits
The pages are interface prototypes. They do not yet upload or analyze real case files, search a complete judgment database, draft verified legal arguments, or predict court outcomes. Do not upload real FIRs, client files, evidence, or personal data. Use fictional sample data only. Legal information must be verified against current official sources and reviewed by a qualified Indian advocate. No AI-generated outcome should be treated as a guaranteed judgment prediction.

## Run locally
Windows PowerShell:
1. `py -m venv .venv`
2. ` .\.venv\Scripts\Activate.ps1` (remove the leading space before running)
3. `pip install -r requirements.txt`
4. `python app.py`
5. Open `http://127.0.0.1:5000`

GitHub stores source code but does not run Flask. Deploy later using a Python hosting service and a production WSGI server. Never use Flask debug mode in production.

## Official starting points
- India Code: https://www.indiacode.nic.in/
- Supreme Court of India: https://www.sci.gov.in/
- eCourts: https://ecourts.gov.in/
- NCRB: https://www.ncrb.gov.in/
