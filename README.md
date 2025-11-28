<a id="readme-top"></a>

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Platform](https://img.shields.io/badge/platform-windows%20%7C%20mac%20%7C%20linux-lightgrey.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/license-demo-green.svg)


<!-- PROJECT -->

<br />
<div align="center">

<h1 align="center">⚖️ ConflictCheck Demo</h1>

  <p align="center">Automated conflict of interest detection for Philippine law firms. Smart, fast, and reliable.
    <br />
    </a>
    &middot;
    <a href="https://github.com/ryberts/conflict-check-demo/issues">Report Bug or Request a Feature</a>
  </p>
</div>

---
<details>
<summary class="toc-summary"><strong>Table of Contents</summary>

- [Live Demo](#live-demo)
- [Features](#features)
- [Quick Start](#quick-start)
  - [Prerequisites](#prerequisites)
  - [Installation \& Run (3 commands)](#installation--run-3-commands)
- [Usage](#usage)
  - [Run Your First Conflict Check](#run-your-first-conflict-check)
  - [Add Your First Client](#add-your-first-client)
- [Key Features Explained](#key-features-explained)
  - [Intelligent Name Matching](#intelligent-name-matching)
  - [Severity Classification](#severity-classification)
  - [What Gets Checked](#what-gets-checked)
- [Project Structure](#project-structure)
- [Testing](#testing)
- [Sample Data](#sample-data)
  - [Try These Searches:](#try-these-searches)
- [Configuration](#configuration)
  - [Similarity Thresholds](#similarity-thresholds)
  - [Reset Demo Data](#reset-demo-data)
- [Security \& Privacy](#security--privacy)
- [Use Cases](#use-cases)
- [Performance](#performance)
- [Tech Stack](#tech-stack)
- [Requirements](#requirements)
- [Troubleshooting](#troubleshooting)
- [Support](#support)
- [Roadmap](#roadmap)
  - [Phase 1: Demo (Current)](#phase-1-demo-current)
  - [Phase 2: Production (After Client Confirmation)](#phase-2-production-after-client-confirmation)
- [License](#license)
- [💼 For Law Firms](#-for-law-firms)
  
</details>

## Live Demo

[![Open in GitHub Codespaces](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://conflictcheck.streamlit.app/)


## Features

- **Instant Conflict Detection**: Check for conflicts in 2 seconds (vs 20 minutes manually)
- **Fuzzy Name Matching**: Catches Filipino name variations (Juan/John, dela Cruz/de la Cruz)
- **Dual Conflict Checking**: Searches both existing clients AND opposing parties
- **Professional Reports**: Generate and download conflict check documentation
- **Client & Matter Management**: Track clients, matters, and opposing parties in one system
- **Demo Ready**: Pre-loaded with 15 sample clients and 20 matters

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Quick Start

### Prerequisites
- Python 3.8+
- Windows, Mac, or Linux

### Installation & Run (3 commands)

```bash
# 1. Clone and setup
git clone https://github.com/yourusername/conflict-check-demo
cd conflict-check-demo

# 2. Install dependencies (2 minutes)
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

Your browser will open automatically at `http://localhost:8501`

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Usage

### Run Your First Conflict Check

1. **Navigate to 🔍 Conflict Check** in the sidebar
2. **Try a sample search** - Click "John dela Cruz" button
3. **See results** - System catches the match with "Juan dela Cruz"
4. **Download report** - Click "📥 Download Report" button

### Add Your First Client

1. **Go to 👥 Clients** tab
2. **Click "➕ Add New Client"** to expand form
3. **Fill in details:**
   - Name: Pedro Gonzales
   - Type: Individual
   - Aliases: Pete Gonzales, Pedro G.
4. **Click "➕ Add Client"** button

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Key Features Explained

### Intelligent Name Matching
- Handles Filipino name variations (Juan ↔ John, Maria ↔ Mary)
- Catches corporate aliases (ABC Corp ↔ ABC Corporation)
- Recognizes acronyms (DPWH ↔ Department of Public Works)

### Severity Classification
- 🔴 **Absolute Conflict** (90%+ match) → Do not proceed
- 🟡 **Potential Conflict** (70-89% match) → Review required
- ✅ **No Conflict** (Below 70%) → Clear to proceed

### What Gets Checked
- ✅ All existing client names and aliases
- ✅ All opposing parties in active and closed matters
- ✅ Name variations and spacing differences

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Project Structure

```
conflictcheck-demo/
├── app.py                      # Main Streamlit application
├── conflict_checker.py         # Core conflict detection engine
├── database.py                 # Database operations (SQLite)
├── demo_data.py               # Sample data loader
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── tests/                      # Test files (optional)
    ├── test_conflicts.py
    ├── test_database.py
    └── test_performance.py
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Testing

Run the test suite to verify everything works:

```bash
# Test conflict detection scenarios
python test_conflicts.py

# Test database operations
python test_database.py

# Test performance (should be < 2 seconds per search)
python test_performance.py
```
<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Sample Data

The demo comes with:
- **15 pre-loaded clients** (individuals and corporations)
- **20 sample legal matters** across various practice areas
- **Built-in conflict scenarios** for testing

### Try These Searches:
- `John dela Cruz` → Matches "Juan dela Cruz" (fuzzy matching)
- `ABC Corp` → Matches "ABC Corporation" (alias matching)
- `Maria Santos` → Shows dual conflict (client + opposing party)
- `New Client` → Clean search (no conflicts)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Configuration

### Similarity Thresholds

Edit `conflict_checker.py` to adjust matching sensitivity:

```python
ABSOLUTE_CONFLICT_THRESHOLD = 90  # 90%+ match = absolute conflict
POTENTIAL_CONFLICT_THRESHOLD = 70  # 70-89% match = potential conflict
```

### Reset Demo Data

From the app:
1. Go to **⚙️ Settings**
2. Click **"🔄 Reset & Repopulate"**
3. Returns to original 15 clients, 20 matters

Or from terminal:
```bash
python demo_data.py
```
<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Security & Privacy

- **Demo Version**: Uses local SQLite database (resets periodically on cloud)
- **Production Version**: Upgrades to Supabase with persistent storage
- **Data Encryption**: All connections use SSL/TLS
- **Access Control**: Multi-user support in production version

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Use Cases

Perfect for:
- Small to medium law firms (1-15 lawyers)
- Solo practitioners
- Legal departments in corporations
- Law school clinics
- Demonstrating conflict checking best practices

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Performance

- ⚡ **Search Speed**: < 2 seconds per conflict check
- 📊 **Capacity**: Demo handles 100+ clients, 200+ matters easily
- 🔄 **Fuzzy Matching**: 99%+ accuracy on Filipino name variations

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Tech Stack

- **Frontend/Backend**: Streamlit 1.28+
- **Database**: SQLite (demo) / Supabase (production)
- **Fuzzy Matching**: FuzzyWuzzy + python-Levenshtein
- **Language**: Python 3.8+
- **Deployment**: Streamlit Cloud (free)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Requirements

See `requirements.txt`:
```
streamlit
fuzzywuzzy
python-Levenshtein
pandas
```
<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Troubleshooting

**App won't start?**
```bash
# Make sure virtual environment is activated
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# Reinstall dependencies
pip install -r requirements.txt
```
<p align="right">(<a href="#readme-top">back to top</a>)</p>

**Database empty?**
```bash
# Reset demo data
python demo_data.py
```

**Search is slow?**
- First search after opening is slower (database initialization)
- Subsequent searches are fast (< 2 seconds)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Support

- **Documentation**: Contact Me or Just read this Repo
- **Issues**: Open a GitHub issue
- **Contact**: [ryanbertlfo@gmail.com]

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Roadmap

### Phase 1: Demo (Current)
- ✅ Core conflict detection
- ✅ Fuzzy name matching
- ✅ Web interface
- ✅ Report generation

### Phase 2: Production (After Client Confirmation)
- 🔄 Persistent cloud database (Supabase)
- 🔄 Multi-user authentication
- 🔄 Advanced audit trails
- 🔄 PDF report generation
- 🔄 Mobile app

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## License

Demo Version - For Evaluation Purposes Only

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## 💼 For Law Firms

Interested in deploying this for your firm with persistent data storage and multi-user support?

**Contact Me For:**
- Custom deployment
- Data migration from existing systems
- Training for your team
- Ongoing support
---

**Built with ❤️ for Philippine Law Firms**

Helping lawyers focus on practicing law, not managing spreadsheets.

<p align="right">(<a href="#readme-top">back to top</a>)</p>