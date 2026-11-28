import MetaTrader5 as mt5

def connect_mt5(account=None, password=None, server=None, path=None):
    """
    Connects to MetaTrader 5 terminal.
    
    Parameters:
    - account (int): Your MT5 trading account number (optional if already logged in)
    - password (str): Your MT5 password (optional if already logged in)
    - server (str): Your broker server name e.g., 'Exness-Real', 'FTMO-Demo'
    - path (str): Full path to terminal64.exe if installed in a custom location
    """
    print("Connecting to MetaTrader 5...")

    # Step 1: Initialize connection to the MT5 terminal application
    init_kwargs = {}
    if path:
        init_kwargs["path"] = path

    if not mt5.initialize(**init_kwargs):
        error_code, error_msg = mt5.last_error()
        print(f"[!] Failed to initialize MT5: {error_msg} (Code: {error_code})")
        print("\nTroubleshooting tips:")
        print(" 1. Make sure MetaTrader 5 desktop application (64-bit) is installed and opened.")
        print(" 2. If MT5 is installed in a custom folder, pass the path to terminal64.exe.")
        print(" 3. Enable 'Allow Algo Trading' in MT5: Tools -> Options -> Expert Advisors.")
        return False

    print("[+] MetaTrader 5 terminal initialized successfully!")
    print(f"    Terminal version: {mt5.version()}")

    # Step 2: Login if credentials are provided
    if account and password and server:
        authorized = mt5.login(login=int(account), password=str(password), server=str(server))
        if not authorized:
            print(f"[!] Failed to login to account #{account}. Error: {mt5.last_error()}")
            mt5.shutdown()
            return False
        print(f"[+] Logged in successfully to account #{account} on {server}!")

    # Step 3: Fetch and display account details
    account_info = mt5.account_info()
    if account_info:
        print("\n" + "=" * 35)
        print("       ACCOUNT DETAILS")
        print("=" * 35)
        print(f" Account ID   : {account_info.login}")
        print(f" Broker Server: {account_info.server}")
        print(f" Balance      : ${account_info.balance:,.2f} {account_info.currency}")
        print(f" Equity       : ${account_info.equity:,.2f} {account_info.currency}")
        print(f" Leverage     : 1:{account_info.leverage}")
        print("=" * 35)

    # Step 4: Check XAUUSD live market price
    symbol = "XAUUSD"
    # Ensure symbol is selected in Market Watch
    mt5.symbol_select(symbol, True)
    tick = mt5.symbol_info_tick(symbol)
    if tick:
        print(f"\n[LIVE TICK] {symbol} => Bid: {tick.bid} | Ask: {tick.ask}")

    return True


if __name__ == "__main__":
    # If MT5 is already opened and logged into your account,
    # you can just call connect_mt5() without arguments:
    connect_mt5()

    # If you want to log in programmatically with credentials:
    # connect_mt5(
    #     account=12345678,
    #     password="your_trading_password",
    #     server="YourBroker-Demo"
    # )
