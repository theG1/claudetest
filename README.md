# Python Project

## Setup

1. Create virtual environment:
```bash
python3 -m venv venv
```

2. Activate virtual environment:
```bash
# On Linux/Mac:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
```
Then edit `.env` and fill in your actual values.

5. (Optional) Set up configuration file:
```bash
cp config.example.py config.py
```
Customize `config.py` as needed for your project.

## Development

Add your Python code here.

## Important Files

### Committed to Git (Templates)
- `.env.example` - Template for environment variables
- `config.example.py` - Template for configuration file
- `requirements.txt` - Python dependencies
- `.gitignore` - Files to exclude from version control

### Not Committed (Contains Sensitive Data)
- `.env` - Your actual environment variables
- `config.py` - Your actual configuration (if using)
- `venv/` - Virtual environment
