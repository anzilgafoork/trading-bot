1. Platform & Signal Source
	• Trading platform: MetaTrader 5 (MT5) 
	• Signal source: Telegram 
	• The bot should monitor the specific Telegram channel/group where my mentor sends signals. 
	• It should automatically detect new messages. 
	• Development and testing must initially be done on an MT5 demo account. 

2. Mentor Signal Format
My mentor sends signals similar to:

🚨 SIGNAL ALERT🚨
🌐 #XAUUSD
📊 Trade Details: 📉 #BUY
⚪️ Entry Point: 4399
🔴 Stop Loss (SL): 4391
🟢 Take Profit 1 (TP1): 4402
🟢 Take Profit 2 (TP2): 4407
🟢 Take Profit 3 (TP3): 4415
⚠️ Keep in mind to not risk more then 1-2% of your balance on this trade
The bot must extract:
	• Symbol 
	• BUY/SELL 
	• Entry price 
	• Stop Loss 
	• TP1 
	• TP2 
	• TP3 
The parser should not depend on emojis, exact spacing, or capitalization.
If the message is missing required information, the bot must reject it instead of guessing.

3. Fixed Lot Size
My fixed lot size is:

0.06 lots
Every trade should use 0.06 lots.
The bot should NOT calculate the lot size from the mentor's 1–2% risk recommendation.
The mentor's risk statement can simply be ignored by the execution system.
The lot size should be configurable so I can change it later without rewriting the program.

4. Take Profit Selection
I only want to use:
	• TP2 
	• TP3 
TP1 must never be used.
The selection system must be:

2 = TP2
3 = TP3
For example:

TP1 = 4402
TP2 = 4407
TP3 = 4415
If I enter:

2
the bot uses:

TP = 4407
If I enter:

3
the bot uses:

TP = 4415
Any input other than 2 or 3 must be rejected.
Only one TP should be used for each trade.

5. Example
If the Telegram signal is:

XAUUSD
BUY
Entry: 4399
SL: 4391
TP1: 4402
TP2: 4407
TP3: 4415
and I select:

3
the bot should prepare:

Symbol: XAUUSD
Direction: BUY
Lot: 0.06
Entry: 4399
SL: 4391
TP: 4415
If I select:

2
it should prepare:

Symbol: XAUUSD
Direction: BUY
Lot: 0.06
Entry: 4399
SL: 4391
TP: 4407

6. Confirmation Before Trading
I want a confirmation step before sending the order to MT5.
The bot should show:

========== TRADE SIGNAL ==========
Symbol: XAUUSD
Direction: BUY
Lot Size: 0.06
Entry: 4399
Stop Loss: 4391
Take Profit: 4415
Selected: TP3
==================================
Confirm Trade?
[YES] [CANCEL]
Only after I select YES should the trade be sent to MT5.
If I select CANCEL, no trade should be placed.

7. Safety Checks
Before executing any trade, the bot must check:
	• Symbol is valid 
	• BUY/SELL is present 
	• Entry is present 
	• SL is present 
	• Selected TP is present 
	• Selected TP is either TP2 or TP3 
	• Lot size is valid 
	• MT5 is connected 
	• Symbol is available 
	• Market is open 
	• Broker allows the requested lot size 
	• Broker's minimum lot is respected 
	• Broker's maximum lot is respected 
	• Broker's lot step is respected 
	• Entry/SL/TP are valid for BUY/SELL 
	• Minimum stop distance is respected 
	• Signal is not a duplicate 
	• Funded-account drawdown protection is satisfied 
The bot must never guess missing information.
If something is invalid:

❌ TRADE REJECTED
Reason: Missing Stop Loss

8. Funded Account Protection
My funded account rules are:

Account starting size: $5,000
Maximum daily loss remaining: $200
Maximum total loss remaining: $500
Profit target: $400
These values should be configurable, not hard-coded.
The bot should monitor:
	• Current balance 
	• Current equity 
	• Floating P/L 
	• Daily P/L 
	• Overall drawdown 
	• Open positions 
The bot must prevent a new trade if it could cause the account to breach the configured daily-loss or maximum-loss limits.
Example:

❌ TRADE BLOCKED
Reason:
Insufficient daily-loss buffer.
The developer must also verify how my specific funding firm calculates:
	• Daily loss 
	• Maximum loss 
	• Floating losses 
	• Commission 
	• Swap 
	• Other account charges 
before implementing the final protection logic.

9. Duplicate Signal Protection
If Telegram sends the same signal more than once, the bot must not create duplicate trades.
Use Telegram message ID, signal ID, hash, or another reliable method to identify previously processed signals.
Example:

⚠️ DUPLICATE SIGNAL
Trade not executed.

10. Telegram Workflow
The complete workflow should be:

Mentor sends signal
        ↓
Telegram receives signal
        ↓
Bot detects message
        ↓
Bot parses signal
        ↓
Bot extracts:
Symbol
BUY/SELL
Entry
SL
TP1
TP2
TP3
        ↓
Bot asks:
2 = TP2
3 = TP3
        ↓
I select 2 or 3
        ↓
Bot applies fixed 0.06 lot
        ↓
Safety checks
        ↓
Confirmation
        ↓
YES
        ↓
MT5 execution

11. MT5 Execution
After confirmation, the bot should execute the trade through MT5.
It must correctly handle:
	• MT5 connection 
	• Symbol selection 
	• BUY/SELL 
	• Lot size = 0.06 
	• Entry 
	• Stop Loss 
	• Selected TP 
	• Price precision/digits 
	• Minimum stop distance 
	• Lot-size restrictions 
	• MT5 execution errors 
	• Order result 
After execution, show:

✅ ORDER EXECUTED
Ticket: 123456789
Symbol: XAUUSD
Direction: BUY
Lot: 0.06
Entry: 4399
SL: 4391
TP: 4415
If execution fails:

❌ ORDER FAILED
Reason: [MT5 error]

12. Entry Order Logic
The mentor provides an Entry Point, so the bot must not blindly place a market order.
The developer should determine whether the signal requires:
	• Market execution 
	• Buy Limit 
	• Buy Stop 
	• Sell Limit 
	• Sell Stop 
based on the current market price and the mentor's entry.
For example, if the mentor gives an entry that has not yet been reached, the bot should be able to use the appropriate pending order rather than immediately entering at the current market price.
This logic should be configurable.

13. Logging
Every signal and trade should be logged.
Log:

Date/Time
Telegram Message ID
Original Telegram Signal
Symbol
BUY/SELL
Entry
SL
TP1
TP2
TP3
Selected TP
Lot Size
MT5 Ticket
Execution Price
Execution Result
Error/Reject Reason
This is important for troubleshooting and checking exactly what the bot did.

14. Configuration
Important settings should be configurable:

Fixed Lot Size = 0.06
Allowed TP:
2, 3
TP1:
Disabled
Confirmation:
Enabled
Maximum Daily Loss:
$200
Maximum Total Loss:
$500
Profit Target:
$400
Duplicate Protection:
Enabled
The bot should have a simple configuration file/settings interface so these values can be changed later.

15. Trading Logic
The bot is not an AI trading strategy and should not make independent market predictions.
Its job is only to automate the mentor's signal.
The logic is:

Telegram Signal
      ↓
Parse
      ↓
Validate
      ↓
Select TP2 or TP3
      ↓
Fixed Lot = 0.06
      ↓
Risk/Account Safety Check
      ↓
Confirmation
      ↓
MT5
The bot should not change the mentor's:
	• Entry 
	• SL 
	• TP 
unless I explicitly configure such a modification.

16. Development Stages
Build it in stages.
Stage 1 — Telegram
Receive and detect new mentor messages.
Stage 2 — Parser
Extract:

XAUUSD
BUY/SELL
Entry
SL
TP1
TP2
TP3
Stage 3 — TP Selection

2 → TP2
3 → TP3
Stage 4 — Confirmation
Display the complete order and require YES/CANCEL.
Stage 5 — MT5 Demo
Connect to an MT5 demo account and execute test trades.
Stage 6 — Account Protection
Implement daily-loss and maximum-drawdown protection.
Stage 7 — Duplicate Protection
Prevent duplicate Telegram signals from creating duplicate trades.
Stage 8 — Logging
Record every signal, decision, order and error.
Stage 9 — Extensive Testing
Test many different Telegram signal formats and MT5 situations before connecting to the funded account.

Final Workflow

             MENTOR
                │
                ▼
          TELEGRAM SIGNAL
                │
                ▼
        TELEGRAM BOT/LISTENER
                │
                ▼
          SIGNAL PARSER
                │
       ┌────────┴────────┐
       │                 │
      TP2                TP3
       │                 │
       2                 3
       │                 │
       └────────┬────────┘
                ▼
        FIXED LOT = 0.06
                │
                ▼
       FUNDED ACCOUNT CHECK
                │
                ▼
          SAFETY CHECKS
                │
                ▼
          CONFIRMATION
          YES / CANCEL
                │
                ▼
              MT5
                │
                ▼
         FUNDED ACCOUNT
Core requirements
Telegram → automatically read signal → enter 2 for TP2 or 3 for TP3 → fixed 0.06 lot → use mentor's Entry + SL + selected TP → safety checks → confirmation → execute through MT5.
Funded-account limits: $200 daily loss, $500 maximum total loss, $400 profit target.
TP1 is never used.
