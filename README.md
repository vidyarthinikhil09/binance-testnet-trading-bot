# Binance Futures Testnet Trading Bot

A robust, production-ready CLI application to execute trades on the Binance Futures Testnet (USDT-M).

This project was built with a strong emphasis on clean architecture, comprehensive input validation, and exceptional user experience.

---

## Features & Highlights

* **Modular Architecture:** Clean separation of concerns between the API client wrapper, order logic, validation, and CLI layers.
* **Enhanced CLI UX (Bonus):** Built using `Typer` and `Rich` to provide a beautiful, colorful, and responsive terminal interface with loading spinners and formatted output tables.
* **Advanced Logging:** Utilizes `RotatingFileHandler` for granular, non-noisy file logging, while keeping console outputs clean and user-friendly.
* **Defensive Programming:** Strict pre-flight validation on all inputs before making API calls.
* **Bonus Order Type:** Supports `STOP_MARKET` orders in addition to `MARKET` and `LIMIT`.

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance client wrapper & connection handling
│   ├── logging_config.py  # Rotating file & Rich console logger setup
│   ├── orders.py          # Core order execution logic
│   └── validators.py      # Input sanitization and validation rules
│
├── logs/                  # Auto-generated directory for .log files
├── .env                   # API Credentials (Not included in source control)
├── cli.py                 # Typer-based Command Line Interface entry point
├── requirements.txt       # Project dependencies
└── README.md
```

---

## Setup Instructions

### 1. Clone or Extract the Repository

Navigate into the project directory.

---

### 2. Set up a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

On **Windows:**

```bash
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Environment Variables

Create a `.env` file in the root directory and add your **Binance Futures Testnet credentials**:

```
BINANCE_TESTNET_API_KEY=your_api_key_here
BINANCE_TESTNET_API_SECRET=your_api_secret_here
```

---

## How to Run Examples

You can view the full help menu and argument list at any time:

```bash
python cli.py --help
```

---

### 1. Place a MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.01
```

---

### 2. Place a LIMIT Order

```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --qty 0.5 --price 4000
```

---

### 3. Place a STOP_MARKET Order (Bonus Feature)

```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --qty 0.01 --stop 50000
```

---

## Assumptions Made

- The user has sufficient **testnet USDT balance** to place the minimum order quantities for their chosen symbol.
- The user is trading strictly on the **USDT-M Futures Testnet**.
- `python-binance` handles the underlying request signing natively.

---

## Notes

- The `.env` file should **never be committed to version control**.
- All runtime logs are automatically stored in the **logs/** directory.
- The CLI interface is optimized for **developer-friendly interaction and readability**.

---

